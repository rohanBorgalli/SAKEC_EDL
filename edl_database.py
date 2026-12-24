"""
SAKEC Second Year (SY) Entrepreneurship Development Laboratory (EDL) Platform
Dual-Backend Cloud Database Layer:
  - Production / Cloud: Supabase PostgreSQL (via DATABASE_URL or SUPABASE_DB_URL)
  - Local Fallback: Thread-safe SQLite3 (WAL mode + 30s busy timeout)
Developed by Dr. Rohan Borgalli — Shah & Anchor Kutchhi Engineering College.
"""

import base64
import hashlib
import hmac
import json
import os
import secrets
import sqlite3
import threading
import time
from datetime import datetime, timezone
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

from edl_curriculum import MINDSET_TRAITS, MODULES, SAKEC_DEPARTMENTS

DATABASE_URL = (os.environ.get("DATABASE_URL") or os.environ.get("SUPABASE_DB_URL") or "").strip()
DB_PATH = os.environ.get("EDL_DB_PATH", "/tmp/sakec_sy_edl.db")
SECRET_KEY = os.environ.get("EDL_SECRET_KEY", "sakec-sy-edl-2026-dr-rohan-borgalli-key")

IS_POSTGRES = DATABASE_URL.startswith(("postgres://", "postgresql://"))

_PG_DRIVER = None
if IS_POSTGRES:
    try:
        import psycopg
        from psycopg.rows import dict_row
        _PG_DRIVER = "psycopg3"
    except ImportError:
        try:
            import psycopg2
            import psycopg2.extras
            _PG_DRIVER = "psycopg2"
        except ImportError as exc:
            raise RuntimeError(
                "DATABASE_URL is set to PostgreSQL/Supabase, but neither psycopg nor psycopg2 is installed. "
                "Run: pip install -r requirements.txt"
            ) from exc

_INIT_LOCK = threading.Lock()
_DB_INITIALIZED = False

RANK_TIERS = [
    (1900, "SAKEC Startup Pioneer"),
    (1400, "Campus Innovator"),
    (900, "Venture Builder"),
    (500, "Opportunity Architect"),
    (200, "Problem Scout"),
    (0, "Curious Explorer"),
]


def db_backend_info() -> dict:
    if IS_POSTGRES:
        host = urlparse(DATABASE_URL).hostname or "supabase"
        label = "Supabase Cloud PostgreSQL" if "supabase" in host.lower() else "Cloud PostgreSQL"
        return {"backend": "postgres", "label": label, "host": host}
    return {"backend": "sqlite", "label": "Local SQLite (Fallback)", "host": DB_PATH}


def _normalize_pg_url(url: str) -> str:
    if url.startswith("postgres://"):
        url = "postgresql://" + url[len("postgres://"):]
    parsed = urlparse(url)
    qs = dict(parse_qsl(parsed.query))
    if "sslmode" not in qs:
        qs["sslmode"] = "require"
    if "connect_timeout" not in qs:
        qs["connect_timeout"] = "15"
    return urlunparse(parsed._replace(query=urlencode(qs)))


class _CompatConn:
    """Unified wrapper around psycopg3 / psycopg2 / sqlite3 with ? -> %s translation."""

    def __init__(self, raw_conn, is_pg: bool):
        self._conn = raw_conn
        self.is_pg = is_pg

    def _adapt_sql(self, sql: str) -> str:
        if not self.is_pg:
            return sql
        return sql.replace("?", "%s")

    def execute(self, sql: str, params=()):
        q = self._adapt_sql(sql)
        if not self.is_pg:
            return self._conn.execute(q, params)
        if _PG_DRIVER == "psycopg3":
            return self._conn.execute(q, params)
        cur = self._conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        cur.execute(q, params)
        return cur

    def insert_returning_id(self, sql: str, params=()) -> int:
        if self.is_pg:
            q = self._adapt_sql(sql).rstrip().rstrip(";") + " RETURNING id"
            cur = self.execute(q, params)
            row = cur.fetchone()
            return int(row["id"])
        cur = self._conn.execute(sql, params)
        return int(cur.lastrowid)

    def commit(self):
        self._conn.commit()

    def rollback(self):
        self._conn.rollback()

    def close(self):
        self._conn.close()


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def compute_rank(xp: int) -> str:
    for threshold, title in RANK_TIERS:
        if xp >= threshold:
            return title
    return "Curious Explorer"


def hash_password(password: str, salt: str | None = None) -> str:
    if not salt:
        salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 120000)
    return f"pbkdf2${salt}${dk.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        scheme, salt, _ = stored_hash.split("$", 2)
        if scheme != "pbkdf2":
            return False
        return hmac.compare_digest(hash_password(password, salt), stored_hash)
    except Exception:
        return False


def create_token(user_id: int, username: str, role: str) -> str:
    payload = {
        "uid": user_id,
        "u": username,
        "r": role,
        "exp": int(time.time()) + 86400 * 7,
    }
    raw = base64.urlsafe_b64encode(json.dumps(payload, separators=(",", ":")).encode("utf-8")).decode("ascii")
    sig = hmac.new(SECRET_KEY.encode("utf-8"), raw.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{raw}.{sig}"


def verify_token(token: str) -> dict | None:
    if not token or "." not in token:
        return None
    try:
        raw, sig = token.split(".", 1)
        expected = hmac.new(SECRET_KEY.encode("utf-8"), raw.encode("utf-8"), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(sig, expected):
            return None
        payload = json.loads(base64.urlsafe_b64decode(raw.encode("ascii")).decode("utf-8"))
        if payload.get("exp", 0) < int(time.time()):
            return None
        return payload
    except Exception:
        return None


def get_conn() -> _CompatConn:
    if IS_POSTGRES:
        pg_url = _normalize_pg_url(DATABASE_URL)
        if _PG_DRIVER == "psycopg3":
            raw = psycopg.connect(pg_url, row_factory=dict_row)
        else:
            raw = psycopg2.connect(pg_url)
        return _CompatConn(raw, is_pg=True)

    parent = os.path.dirname(DB_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    raw = sqlite3.connect(DB_PATH, timeout=30.0)
    raw.row_factory = sqlite3.Row
    raw.execute("PRAGMA busy_timeout = 30000;")
    raw.execute("PRAGMA foreign_keys = ON;")
    return _CompatConn(raw, is_pg=False)


def _schema_statements(is_pg: bool) -> list[str]:
    pk_auto = "SERIAL PRIMARY KEY" if is_pg else "INTEGER PRIMARY KEY AUTOINCREMENT"
    return [
        f"""
        CREATE TABLE IF NOT EXISTS edl_users (
            id {pk_auto},
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'student',
            department TEXT NOT NULL DEFAULT 'Computer Engineering (COMPS)',
            prn TEXT DEFAULT '',
            division TEXT DEFAULT 'A',
            xp INTEGER NOT NULL DEFAULT 0,
            rank_title TEXT NOT NULL DEFAULT 'Curious Explorer',
            created_at TEXT NOT NULL
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS edl_settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS edl_module_progress (
            user_id INTEGER NOT NULL,
            module_id INTEGER NOT NULL,
            unlocked INTEGER NOT NULL DEFAULT 0,
            gamified_done INTEGER NOT NULL DEFAULT 0,
            mcq_score INTEGER NOT NULL DEFAULT 0,
            mcq_passed INTEGER NOT NULL DEFAULT 0,
            reflection_score INTEGER NOT NULL DEFAULT 0,
            reflection_passed INTEGER NOT NULL DEFAULT 0,
            sjt_passed INTEGER NOT NULL DEFAULT 0,
            completed INTEGER NOT NULL DEFAULT 0,
            completed_at TEXT DEFAULT '',
            updated_at TEXT NOT NULL,
            PRIMARY KEY (user_id, module_id),
            FOREIGN KEY (user_id) REFERENCES edl_users(id) ON DELETE CASCADE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS edl_gamified_artifacts (
            user_id INTEGER NOT NULL,
            module_id INTEGER NOT NULL,
            payload_json TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            PRIMARY KEY (user_id, module_id),
            FOREIGN KEY (user_id) REFERENCES edl_users(id) ON DELETE CASCADE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS edl_reflections (
            user_id INTEGER NOT NULL,
            module_id INTEGER NOT NULL,
            entry_text TEXT NOT NULL DEFAULT '',
            followup_question TEXT NOT NULL DEFAULT '',
            followup_answer TEXT NOT NULL DEFAULT '',
            rubric_json TEXT NOT NULL DEFAULT '{}',
            score INTEGER NOT NULL DEFAULT 0,
            feedback TEXT NOT NULL DEFAULT '',
            passed INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT NOT NULL,
            PRIMARY KEY (user_id, module_id),
            FOREIGN KEY (user_id) REFERENCES edl_users(id) ON DELETE CASCADE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS edl_mindset_scores (
            user_id INTEGER NOT NULL,
            trait_key TEXT NOT NULL,
            score INTEGER NOT NULL DEFAULT 35,
            updated_at TEXT NOT NULL,
            PRIMARY KEY (user_id, trait_key),
            FOREIGN KEY (user_id) REFERENCES edl_users(id) ON DELETE CASCADE
        )
        """,
        f"""
        CREATE TABLE IF NOT EXISTS edl_ai_chats (
            id {pk_auto},
            user_id INTEGER NOT NULL,
            module_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            provider TEXT DEFAULT '',
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES edl_users(id) ON DELETE CASCADE
        )
        """,
    ]


def ensure_db():
    global _DB_INITIALIZED
    if _DB_INITIALIZED:
        return
    with _INIT_LOCK:
        if _DB_INITIALIZED:
            return
        conn = get_conn()
        try:
            if not conn.is_pg:
                conn.execute("PRAGMA journal_mode = WAL;")
            for stmt in _schema_statements(conn.is_pg):
                conn.execute(stmt)
            _seed_defaults(conn)
            conn.commit()
            _DB_INITIALIZED = True
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()


def _init_user_learning_rows(conn: _CompatConn, user_id: int, unlock_all: bool = False):
    now = utc_now()
    for mod in MODULES:
        unlocked = 1 if (unlock_all or mod["id"] == 1) else 0
        conn.execute(
            """
            INSERT INTO edl_module_progress (user_id, module_id, unlocked, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT (user_id, module_id) DO NOTHING
            """,
            (user_id, mod["id"], unlocked, now),
        )
    for trait in MINDSET_TRAITS:
        conn.execute(
            """
            INSERT INTO edl_mindset_scores (user_id, trait_key, score, updated_at)
            VALUES (?, ?, 35, ?)
            ON CONFLICT (user_id, trait_key) DO NOTHING
            """,
            (user_id, trait["key"], now),
        )


def _seed_defaults(conn: _CompatConn):
    now = utc_now()
    default_ai = {
        "provider": os.environ.get("EDL_AI_PROVIDER", "builtin"),
        "base_url": os.environ.get("EDL_PARAM_SHAVAK_URL", "http://10.10.1.50:11434/v1"),
        "model": os.environ.get("EDL_AI_MODEL", ""),
        "api_key": os.environ.get("EDL_AI_API_KEY", ""),
        "allow_student_byok": True,
    }
    conn.execute(
        """
        INSERT INTO edl_settings (key, value, updated_at) VALUES ('ai_config', ?, ?)
        ON CONFLICT (key) DO NOTHING
        """,
        (json.dumps(default_ai), now),
    )

    seed_users = [
        ("rohan.borgalli", "SakecEDL@2026", "Dr. Rohan Borgalli", "admin", "Electronics & Telecommunication (EXTC)", "FAC-TBI-01", "ALL"),
        ("faculty.edl", "SakecFac@2026", "EDL Faculty Mentor", "faculty", "Computer Engineering (COMPS)", "FAC-EDL-02", "ALL"),
        ("sy.student", "SakecSY@2026", "Aarav Kulkarni (SY Demo)", "student", "Computer Engineering (COMPS)", "SY2026COMPS001", "A"),
    ]
    for uname, pwd, full_name, role, dept, prn, div in seed_users:
        row = conn.execute("SELECT id FROM edl_users WHERE username = ?", (uname,)).fetchone()
        if not row:
            uid = conn.insert_returning_id(
                """
                INSERT INTO edl_users (username, password_hash, full_name, role, department, prn, division, xp, rank_title, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, 0, 'Curious Explorer', ?)
                """,
                (uname, hash_password(pwd), full_name, role, dept, prn, div, now),
            )
            _init_user_learning_rows(conn, uid, unlock_all=(role in ("admin", "faculty")))


def register_student(username: str, password: str, full_name: str, department: str, prn: str, division: str) -> tuple[dict | None, str | None]:
    ensure_db()
    username = (username or "").strip().lower()
    full_name = (full_name or "").strip()
    prn = (prn or "").strip().upper()
    division = (division or "A").strip().upper()[:6]
    if len(username) < 3 or " " in username:
        return None, "Username must be at least 3 characters with no spaces."
    if len(password or "") < 6:
        return None, "Password must be at least 6 characters."
    if not full_name:
        return None, "Please enter your full name."
    if department not in SAKEC_DEPARTMENTS:
        department = SAKEC_DEPARTMENTS[0]

    conn = get_conn()
    try:
        existing = conn.execute("SELECT id FROM edl_users WHERE username = ?", (username,)).fetchone()
        if existing:
            return None, "This username is already registered. Please sign in or choose another."
        now = utc_now()
        uid = conn.insert_returning_id(
            """
            INSERT INTO edl_users (username, password_hash, full_name, role, department, prn, division, xp, rank_title, created_at)
            VALUES (?, ?, ?, 'student', ?, ?, ?, 0, 'Curious Explorer', ?)
            """,
            (username, hash_password(password), full_name, department, prn, division, now),
        )
        _init_user_learning_rows(conn, uid, unlock_all=False)
        conn.commit()
        user = get_user_by_id(uid)
        return user, None
    finally:
        conn.close()


def authenticate_user(username: str, password: str) -> dict | None:
    ensure_db()
    username = (username or "").strip().lower()
    conn = get_conn()
    try:
        row = conn.execute("SELECT * FROM edl_users WHERE username = ?", (username,)).fetchone()
        if not row or not verify_password(password or "", row["password_hash"]):
            return None
        return _public_user(dict(row))
    finally:
        conn.close()


def get_user_by_id(user_id: int) -> dict | None:
    ensure_db()
    conn = get_conn()
    try:
        row = conn.execute("SELECT * FROM edl_users WHERE id = ?", (user_id,)).fetchone()
        return _public_user(dict(row)) if row else None
    finally:
        conn.close()


def _public_user(row: dict) -> dict:
    row.pop("password_hash", None)
    return row


def get_platform_ai_settings(include_secret: bool = False) -> dict:
    ensure_db()
    conn = get_conn()
    try:
        row = conn.execute("SELECT value FROM edl_settings WHERE key = 'ai_config'").fetchone()
        cfg = json.loads(row["value"]) if row else {
            "provider": "builtin",
            "base_url": "http://10.10.1.50:11434/v1",
            "model": "",
            "api_key": "",
            "allow_student_byok": True,
        }
        if not include_secret:
            has_key = bool(cfg.get("api_key"))
            masked = (cfg["api_key"][:4] + "..." + cfg["api_key"][-4:]) if len(cfg.get("api_key", "")) > 8 else ("••••" if has_key else "")
            cfg = {**cfg, "api_key": "", "has_platform_key": has_key, "masked_key": masked}
        return cfg
    finally:
        conn.close()


def save_platform_ai_settings(new_cfg: dict) -> dict:
    ensure_db()
    current = get_platform_ai_settings(include_secret=True)
    provider = (new_cfg.get("provider") or current.get("provider") or "builtin").strip().lower()
    if provider not in ("param_shavak", "groq", "gemini", "openai", "custom", "builtin"):
        provider = "builtin"
    api_key = new_cfg.get("api_key")
    if api_key is None or (api_key == "" and not new_cfg.get("clear_key")):
        api_key = current.get("api_key", "")
    updated = {
        "provider": provider,
        "base_url": (new_cfg.get("base_url") or current.get("base_url") or "").strip(),
        "model": (new_cfg.get("model") or "").strip(),
        "api_key": api_key.strip(),
        "allow_student_byok": bool(new_cfg.get("allow_student_byok", True)),
    }
    conn = get_conn()
    try:
        conn.execute(
            """
            INSERT INTO edl_settings (key, value, updated_at) VALUES ('ai_config', ?, ?)
            ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value, updated_at = EXCLUDED.updated_at
            """,
            (json.dumps(updated), utc_now()),
        )
        conn.commit()
    finally:
        conn.close()
    return get_platform_ai_settings(include_secret=False)


def award_xp(conn: _CompatConn, user_id: int, delta: int) -> tuple[int, str]:
    row = conn.execute("SELECT xp FROM edl_users WHERE id = ?", (user_id,)).fetchone()
    new_xp = max(0, (row["xp"] if row else 0) + delta)
    new_rank = compute_rank(new_xp)
    conn.execute("UPDATE edl_users SET xp = ?, rank_title = ? WHERE id = ?", (new_xp, new_rank, user_id))
    return new_xp, new_rank


def boost_mindset(conn: _CompatConn, user_id: int, trait_key: str, delta: int):
    row = conn.execute(
        "SELECT score FROM edl_mindset_scores WHERE user_id = ? AND trait_key = ?",
        (user_id, trait_key),
    ).fetchone()
    current = row["score"] if row else 35
    updated = max(10, min(100, current + delta))
    conn.execute(
        """
        INSERT INTO edl_mindset_scores (user_id, trait_key, score, updated_at)
        VALUES (?, ?, ?, ?)
        ON CONFLICT (user_id, trait_key) DO UPDATE SET score = EXCLUDED.score, updated_at = EXCLUDED.updated_at
        """,
        (user_id, trait_key, updated, utc_now()),
    )


def _check_and_unlock_next(conn: _CompatConn, user_id: int, module_id: int) -> dict:
    prog = conn.execute(
        "SELECT * FROM edl_module_progress WHERE user_id = ? AND module_id = ?",
        (user_id, module_id),
    ).fetchone()
    if not prog:
        return {"completed_now": False, "unlocked_next": None}
    all_gates = bool(prog["mcq_passed"] and prog["reflection_passed"] and prog["sjt_passed"])
    completed_now = False
    unlocked_next = None
    now = utc_now()
    if all_gates and not prog["completed"]:
        mod = next((m for m in MODULES if m["id"] == module_id), None)
        bonus_xp = mod["xp_reward"] if mod else 150
        conn.execute(
            """
            UPDATE edl_module_progress
            SET completed = 1, completed_at = ?, updated_at = ?
            WHERE user_id = ? AND module_id = ?
            """,
            (now, now, user_id, module_id),
        )
        award_xp(conn, user_id, bonus_xp)
        if mod:
            boost_mindset(conn, user_id, mod["trait"], 12)
        completed_now = True
        if module_id < len(MODULES):
            next_id = module_id + 1
            conn.execute(
                "UPDATE edl_module_progress SET unlocked = 1, updated_at = ? WHERE user_id = ? AND module_id = ?",
                (now, user_id, next_id),
            )
            unlocked_next = next_id
    return {"completed_now": completed_now, "unlocked_next": unlocked_next}


def get_student_dashboard(user_id: int) -> dict:
    ensure_db()
    conn = get_conn()
    try:
        user = conn.execute("SELECT * FROM edl_users WHERE id = ?", (user_id,)).fetchone()
        if not user:
            return {}
        user_dict = _public_user(dict(user))
        _init_user_learning_rows(conn, user_id, unlock_all=(user_dict["role"] in ("admin", "faculty")))
        conn.commit()

        prog_rows = conn.execute(
            "SELECT * FROM edl_module_progress WHERE user_id = ? ORDER BY module_id ASC",
            (user_id,),
        ).fetchall()
        prog_map = {r["module_id"]: dict(r) for r in prog_rows}

        mindset_rows = conn.execute(
            "SELECT trait_key, score FROM edl_mindset_scores WHERE user_id = ?",
            (user_id,),
        ).fetchall()
        mindset_map = {r["trait_key"]: r["score"] for r in mindset_rows}

        modules_summary = []
        completed_count = 0
        badges = []
        for m in MODULES:
            p = prog_map.get(m["id"], {})
            is_completed = bool(p.get("completed"))
            if is_completed:
                completed_count += 1
                badges.append({"module_id": m["id"], "code": m["code"], "badge": m["badge"]})
            modules_summary.append(
                {
                    "id": m["id"],
                    "code": m["code"],
                    "title": m["title"],
                    "subtitle": m["subtitle"],
                    "badge": m["badge"],
                    "xp_reward": m["xp_reward"],
                    "trait": m["trait"],
                    "policy_anchor": m["policy_anchor"],
                    "unlocked": bool(p.get("unlocked") or user_dict["role"] in ("admin", "faculty")),
                    "gamified_done": bool(p.get("gamified_done")),
                    "mcq_score": p.get("mcq_score", 0),
                    "mcq_passed": bool(p.get("mcq_passed")),
                    "reflection_score": p.get("reflection_score", 0),
                    "reflection_passed": bool(p.get("reflection_passed")),
                    "sjt_passed": bool(p.get("sjt_passed")),
                    "completed": is_completed,
                }
            )

        mindset_radar = [
            {"key": t["key"], "label": t["label"], "score": mindset_map.get(t["key"], 35)}
            for t in MINDSET_TRAITS
        ]

        return {
            "user": user_dict,
            "completed_count": completed_count,
            "total_modules": len(MODULES),
            "badges": badges,
            "mindset_radar": mindset_radar,
            "modules": modules_summary,
            "platform_ai": get_platform_ai_settings(include_secret=False),
            "db_info": db_backend_info(),
        }
    finally:
        conn.close()


def get_module_state(user_id: int, module_id: int, role: str) -> dict | None:
    ensure_db()
    conn = get_conn()
    try:
        prog = conn.execute(
            "SELECT * FROM edl_module_progress WHERE user_id = ? AND module_id = ?",
            (user_id, module_id),
        ).fetchone()
        if not prog:
            _init_user_learning_rows(conn, user_id, unlock_all=(role in ("admin", "faculty")))
            conn.commit()
            prog = conn.execute(
                "SELECT * FROM edl_module_progress WHERE user_id = ? AND module_id = ?",
                (user_id, module_id),
            ).fetchone()
        if not prog["unlocked"] and role not in ("admin", "faculty"):
            return None

        art = conn.execute(
            "SELECT payload_json, updated_at FROM edl_gamified_artifacts WHERE user_id = ? AND module_id = ?",
            (user_id, module_id),
        ).fetchone()
        refl = conn.execute(
            "SELECT * FROM edl_reflections WHERE user_id = ? AND module_id = ?",
            (user_id, module_id),
        ).fetchone()
        chats = conn.execute(
            "SELECT role, content, provider, created_at FROM edl_ai_chats WHERE user_id = ? AND module_id = ? ORDER BY id ASC LIMIT 24",
            (user_id, module_id),
        ).fetchall()

        refl_dict = dict(refl) if refl else None
        if refl_dict:
            try:
                refl_dict["rubric"] = json.loads(refl_dict.get("rubric_json") or "{}")
            except Exception:
                refl_dict["rubric"] = {}

        return {
            "progress": dict(prog),
            "gamified_artifact": json.loads(art["payload_json"]) if art else {},
            "reflection": refl_dict,
            "chats": [dict(c) for c in chats],
        }
    finally:
        conn.close()


def save_gamified_artifact(user_id: int, module_id: int, payload: dict) -> dict:
    ensure_db()
    conn = get_conn()
    try:
        now = utc_now()
        prog = conn.execute(
            "SELECT gamified_done FROM edl_module_progress WHERE user_id = ? AND module_id = ?",
            (user_id, module_id),
        ).fetchone()
        first_time = not (prog and prog["gamified_done"])
        conn.execute(
            """
            INSERT INTO edl_gamified_artifacts (user_id, module_id, payload_json, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT (user_id, module_id) DO UPDATE SET payload_json = EXCLUDED.payload_json, updated_at = EXCLUDED.updated_at
            """,
            (user_id, module_id, json.dumps(payload), now),
        )
        conn.execute(
            "UPDATE edl_module_progress SET gamified_done = 1, updated_at = ? WHERE user_id = ? AND module_id = ?",
            (now, user_id, module_id),
        )
        xp_awarded = 0
        if first_time:
            xp_awarded = 50
            award_xp(conn, user_id, xp_awarded)
        conn.commit()
        user = conn.execute("SELECT xp, rank_title FROM edl_users WHERE id = ?", (user_id,)).fetchone()
        return {"saved": True, "xp_awarded": xp_awarded, "xp": user["xp"], "rank_title": user["rank_title"]}
    finally:
        conn.close()


def record_mcq_attempt(user_id: int, module_id: int, score_pct: int, passed: bool) -> dict:
    ensure_db()
    conn = get_conn()
    try:
        now = utc_now()
        prog = conn.execute(
            "SELECT mcq_score, mcq_passed FROM edl_module_progress WHERE user_id = ? AND module_id = ?",
            (user_id, module_id),
        ).fetchone()
        prev_passed = bool(prog["mcq_passed"]) if prog else False
        best_score = max(score_pct, prog["mcq_score"] if prog else 0)
        new_passed = 1 if (passed or prev_passed) else 0
        conn.execute(
            "UPDATE edl_module_progress SET mcq_score = ?, mcq_passed = ?, updated_at = ? WHERE user_id = ? AND module_id = ?",
            (best_score, new_passed, now, user_id, module_id),
        )
        xp_awarded = 0
        if passed and not prev_passed:
            xp_awarded = 40
            award_xp(conn, user_id, xp_awarded)
        unlock_info = _check_and_unlock_next(conn, user_id, module_id)
        conn.commit()
        user = conn.execute("SELECT xp, rank_title FROM edl_users WHERE id = ?", (user_id,)).fetchone()
        return {
            "xp_awarded": xp_awarded,
            "xp": user["xp"],
            "rank_title": user["rank_title"],
            **unlock_info,
        }
    finally:
        conn.close()


def save_reflection_result(
    user_id: int,
    module_id: int,
    entry_text: str,
    followup_question: str,
    followup_answer: str,
    rubric: dict,
    score: int,
    feedback: str,
    passed: bool,
) -> dict:
    ensure_db()
    conn = get_conn()
    try:
        now = utc_now()
        prog = conn.execute(
            "SELECT reflection_passed FROM edl_module_progress WHERE user_id = ? AND module_id = ?",
            (user_id, module_id),
        ).fetchone()
        prev_passed = bool(prog["reflection_passed"]) if prog else False
        final_passed = 1 if (passed or prev_passed) else 0
        conn.execute(
            """
            INSERT INTO edl_reflections
            (user_id, module_id, entry_text, followup_question, followup_answer, rubric_json, score, feedback, passed, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT (user_id, module_id) DO UPDATE SET
                entry_text = EXCLUDED.entry_text,
                followup_question = EXCLUDED.followup_question,
                followup_answer = EXCLUDED.followup_answer,
                rubric_json = EXCLUDED.rubric_json,
                score = EXCLUDED.score,
                feedback = EXCLUDED.feedback,
                passed = EXCLUDED.passed,
                updated_at = EXCLUDED.updated_at
            """,
            (user_id, module_id, entry_text, followup_question, followup_answer, json.dumps(rubric), score, feedback, final_passed, now),
        )
        conn.execute(
            "UPDATE edl_module_progress SET reflection_score = ?, reflection_passed = ?, updated_at = ? WHERE user_id = ? AND module_id = ?",
            (score, final_passed, now, user_id, module_id),
        )
        xp_awarded = 0
        if passed and not prev_passed:
            xp_awarded = 50
            award_xp(conn, user_id, xp_awarded)
        unlock_info = _check_and_unlock_next(conn, user_id, module_id)
        conn.commit()
        user = conn.execute("SELECT xp, rank_title FROM edl_users WHERE id = ?", (user_id,)).fetchone()
        return {
            "xp_awarded": xp_awarded,
            "xp": user["xp"],
            "rank_title": user["rank_title"],
            **unlock_info,
        }
    finally:
        conn.close()


def record_sjt_attempt(user_id: int, module_id: int, trait_key: str, passed: bool, boost: int) -> dict:
    ensure_db()
    conn = get_conn()
    try:
        now = utc_now()
        prog = conn.execute(
            "SELECT sjt_passed FROM edl_module_progress WHERE user_id = ? AND module_id = ?",
            (user_id, module_id),
        ).fetchone()
        prev_passed = bool(prog["sjt_passed"]) if prog else False
        new_passed = 1 if (passed or prev_passed) else 0
        conn.execute(
            "UPDATE edl_module_progress SET sjt_passed = ?, updated_at = ? WHERE user_id = ? AND module_id = ?",
            (new_passed, now, user_id, module_id),
        )
        xp_awarded = 0
        if passed and not prev_passed:
            xp_awarded = 40
            award_xp(conn, user_id, xp_awarded)
            boost_mindset(conn, user_id, trait_key, boost)
        unlock_info = _check_and_unlock_next(conn, user_id, module_id)
        conn.commit()
        user = conn.execute("SELECT xp, rank_title FROM edl_users WHERE id = ?", (user_id,)).fetchone()
        return {
            "xp_awarded": xp_awarded,
            "xp": user["xp"],
            "rank_title": user["rank_title"],
            **unlock_info,
        }
    finally:
        conn.close()


def append_ai_chat(user_id: int, module_id: int, role: str, content: str, provider: str = ""):
    ensure_db()
    conn = get_conn()
    try:
        conn.execute(
            "INSERT INTO edl_ai_chats (user_id, module_id, role, content, provider, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (user_id, module_id, role, content, provider, utc_now()),
        )
        conn.commit()
    finally:
        conn.close()


def get_leaderboard(department: str = "") -> list[dict]:
    ensure_db()
    conn = get_conn()
    try:
        if department:
            rows = conn.execute(
                """
                SELECT u.id, u.full_name, u.department, u.division, u.xp, u.rank_title,
                       COALESCE(SUM(CASE WHEN p.completed = 1 THEN 1 ELSE 0 END), 0) AS modules_completed
                FROM edl_users u
                LEFT JOIN edl_module_progress p ON u.id = p.user_id
                WHERE u.role = 'student' AND u.department = ?
                GROUP BY u.id, u.full_name, u.department, u.division, u.xp, u.rank_title
                ORDER BY u.xp DESC, modules_completed DESC, u.id ASC
                LIMIT 50
                """,
                (department,),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT u.id, u.full_name, u.department, u.division, u.xp, u.rank_title,
                       COALESCE(SUM(CASE WHEN p.completed = 1 THEN 1 ELSE 0 END), 0) AS modules_completed
                FROM edl_users u
                LEFT JOIN edl_module_progress p ON u.id = p.user_id
                WHERE u.role = 'student'
                GROUP BY u.id, u.full_name, u.department, u.division, u.xp, u.rank_title
                ORDER BY u.xp DESC, modules_completed DESC, u.id ASC
                LIMIT 50
                """
            ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_admin_students_overview(department: str = "") -> dict:
    ensure_db()
    conn = get_conn()
    try:
        params = []
        where = "WHERE u.role = 'student'"
        if department:
            where += " AND u.department = ?"
            params.append(department)
        rows = conn.execute(
            f"""
            SELECT u.id, u.username, u.full_name, u.department, u.prn, u.division, u.xp, u.rank_title, u.created_at,
                   COALESCE(SUM(CASE WHEN p.completed = 1 THEN 1 ELSE 0 END), 0) AS modules_completed,
                   COALESCE(SUM(CASE WHEN p.gamified_done = 1 THEN 1 ELSE 0 END), 0) AS games_completed,
                   COALESCE(SUM(CASE WHEN p.reflection_passed = 1 THEN 1 ELSE 0 END), 0) AS reflections_passed
            FROM edl_users u
            LEFT JOIN edl_module_progress p ON u.id = p.user_id
            {where}
            GROUP BY u.id, u.username, u.full_name, u.department, u.prn, u.division, u.xp, u.rank_title, u.created_at
            ORDER BY u.xp DESC, u.created_at DESC
            """,
            params,
        ).fetchall()

        students = []
        for r in rows:
            d = dict(r)
            ms = conn.execute(
                "SELECT AVG(score) AS avg_mindset FROM edl_mindset_scores WHERE user_id = ?",
                (d["id"],),
            ).fetchone()
            d["avg_mindset"] = round(float(ms["avg_mindset"] or 35), 1)
            latest_refl = conn.execute(
                "SELECT module_id, entry_text, score, passed, updated_at FROM edl_reflections WHERE user_id = ? ORDER BY updated_at DESC LIMIT 1",
                (d["id"],),
            ).fetchone()
            d["latest_reflection"] = dict(latest_refl) if latest_refl else None
            students.append(d)

        dept_rows = conn.execute(
            """
            SELECT department, COUNT(*) AS student_count, ROUND(AVG(xp), 1) AS avg_xp
            FROM edl_users WHERE role = 'student'
            GROUP BY department ORDER BY avg_xp DESC
            """
        ).fetchall()

        return {
            "total_students": len(students),
            "db_info": db_backend_info(),
            "departments_summary": [
                {
                    "department": d["department"],
                    "student_count": int(d["student_count"]),
                    "avg_xp": float(d["avg_xp"] or 0),
                }
                for d in dept_rows
            ],
            "students": students,
        }
    finally:
        conn.close()


def admin_list_all_users(department: str = "", role_filter: str = "") -> dict:
    ensure_db()
    conn = get_conn()
    try:
        clauses = []
        params = []
        if department:
            clauses.append("u.department = ?")
            params.append(department)
        if role_filter in ("student", "faculty", "admin"):
            clauses.append("u.role = ?")
            params.append(role_filter)
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        rows = conn.execute(
            f"""
            SELECT u.id, u.username, u.full_name, u.role, u.department, u.prn, u.division, u.xp, u.rank_title, u.created_at,
                   COALESCE(SUM(CASE WHEN p.completed = 1 THEN 1 ELSE 0 END), 0) AS modules_completed,
                   COALESCE(SUM(CASE WHEN p.gamified_done = 1 THEN 1 ELSE 0 END), 0) AS games_completed,
                   COALESCE(SUM(CASE WHEN p.reflection_passed = 1 THEN 1 ELSE 0 END), 0) AS reflections_passed
            FROM edl_users u
            LEFT JOIN edl_module_progress p ON u.id = p.user_id
            {where}
            GROUP BY u.id, u.username, u.full_name, u.role, u.department, u.prn, u.division, u.xp, u.rank_title, u.created_at
            ORDER BY CASE u.role WHEN 'admin' THEN 0 WHEN 'faculty' THEN 1 ELSE 2 END, u.xp DESC, u.created_at DESC
            """,
            params,
        ).fetchall()

        users = []
        for r in rows:
            d = dict(r)
            ms = conn.execute(
                "SELECT AVG(score) AS avg_mindset FROM edl_mindset_scores WHERE user_id = ?",
                (d["id"],),
            ).fetchone()
            d["avg_mindset"] = round(float(ms["avg_mindset"] or 35), 1)
            users.append(d)

        dept_rows = conn.execute(
            """
            SELECT department, COUNT(*) AS student_count, ROUND(AVG(xp), 1) AS avg_xp
            FROM edl_users WHERE role = 'student'
            GROUP BY department ORDER BY avg_xp DESC
            """
        ).fetchall()

        return {
            "total_users": len(users),
            "db_info": db_backend_info(),
            "departments_summary": [
                {
                    "department": d["department"],
                    "student_count": int(d["student_count"]),
                    "avg_xp": float(d["avg_xp"] or 0),
                }
                for d in dept_rows
            ],
            "users": users,
        }
    finally:
        conn.close()


def admin_create_user(
    username: str,
    password: str,
    full_name: str,
    role: str,
    department: str,
    prn: str = "",
    division: str = "A",
) -> tuple[dict | None, str | None]:
    ensure_db()
    username = (username or "").strip().lower()
    full_name = (full_name or "").strip()
    role = (role or "student").strip().lower()
    prn = (prn or "").strip().upper()
    division = (division or "A").strip().upper()[:6]

    if role not in ("student", "faculty", "admin"):
        return None, "Role must be student, faculty, or admin."
    if len(username) < 3 or " " in username:
        return None, "Username must be at least 3 characters with no spaces."
    if len(password or "") < 6:
        return None, "Password must be at least 6 characters."
    if not full_name:
        return None, "Full name is required."
    if department not in SAKEC_DEPARTMENTS:
        department = SAKEC_DEPARTMENTS[0]

    conn = get_conn()
    try:
        existing = conn.execute("SELECT id FROM edl_users WHERE username = ?", (username,)).fetchone()
        if existing:
            return None, f"Username '{username}' already exists."
        now = utc_now()
        uid = conn.insert_returning_id(
            """
            INSERT INTO edl_users (username, password_hash, full_name, role, department, prn, division, xp, rank_title, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, 0, 'Curious Explorer', ?)
            """,
            (username, hash_password(password), full_name, role, department, prn, division, now),
        )
        _init_user_learning_rows(conn, uid, unlock_all=(role in ("admin", "faculty")))
        conn.commit()
        return get_user_by_id(uid), None
    finally:
        conn.close()


def admin_update_user_password(target_user_id: int, new_password: str) -> tuple[bool, str | None]:
    ensure_db()
    if len(new_password or "") < 6:
        return False, "New password must be at least 6 characters."
    conn = get_conn()
    try:
        row = conn.execute("SELECT id FROM edl_users WHERE id = ?", (target_user_id,)).fetchone()
        if not row:
            return False, "User not found."
        conn.execute(
            "UPDATE edl_users SET password_hash = ? WHERE id = ?",
            (hash_password(new_password), target_user_id),
        )
        conn.commit()
        return True, None
    finally:
        conn.close()


def admin_delete_user(target_user_id: int, acting_admin_id: int) -> tuple[bool, str | None]:
    ensure_db()
    if int(target_user_id) == int(acting_admin_id):
        return False, "You cannot delete your own currently signed-in Admin account."
    conn = get_conn()
    try:
        row = conn.execute("SELECT id, username FROM edl_users WHERE id = ?", (target_user_id,)).fetchone()
        if not row:
            return False, "User not found."
        conn.execute("DELETE FROM edl_users WHERE id = ?", (target_user_id,))
        conn.commit()
        return True, None
    finally:
        conn.close()


def admin_get_user_progress_detail(target_user_id: int) -> dict | None:
    ensure_db()
    conn = get_conn()
    try:
        user = conn.execute("SELECT * FROM edl_users WHERE id = ?", (target_user_id,)).fetchone()
        if not user:
            return None
        user_dict = _public_user(dict(user))
        prog_rows = conn.execute(
            "SELECT * FROM edl_module_progress WHERE user_id = ? ORDER BY module_id ASC",
            (target_user_id,),
        ).fetchall()
        prog_map = {r["module_id"]: dict(r) for r in prog_rows}

        refl_rows = conn.execute(
            "SELECT module_id, entry_text, followup_answer, score, passed, updated_at FROM edl_reflections WHERE user_id = ?",
            (target_user_id,),
        ).fetchall()
        refl_map = {r["module_id"]: dict(r) for r in refl_rows}

        mindset_rows = conn.execute(
            "SELECT trait_key, score FROM edl_mindset_scores WHERE user_id = ?",
            (target_user_id,),
        ).fetchall()
        ms_map = {r["trait_key"]: r["score"] for r in mindset_rows}

        modules_detail = []
        for m in MODULES:
            p = prog_map.get(m["id"], {})
            rf = refl_map.get(m["id"])
            modules_detail.append({
                "id": m["id"],
                "code": m["code"],
                "title": m["title"],
                "unlocked": bool(p.get("unlocked")),
                "gamified_done": bool(p.get("gamified_done")),
                "mcq_score": p.get("mcq_score", 0),
                "mcq_passed": bool(p.get("mcq_passed")),
                "reflection_score": p.get("reflection_score", 0),
                "reflection_passed": bool(p.get("reflection_passed")),
                "sjt_passed": bool(p.get("sjt_passed")),
                "completed": bool(p.get("completed")),
                "completed_at": p.get("completed_at", ""),
                "reflection_excerpt": (rf["entry_text"][:180] + ("..." if len(rf["entry_text"]) > 180 else "")) if rf and rf.get("entry_text") else "",
            })

        return {
            "user": user_dict,
            "mindset": [{"key": t["key"], "label": t["label"], "score": ms_map.get(t["key"], 35)} for t in MINDSET_TRAITS],
            "modules": modules_detail,
        }
    finally:
        conn.close()
