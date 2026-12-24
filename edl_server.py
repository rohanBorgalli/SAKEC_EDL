"""
SAKEC Second Year (SY) Entrepreneurship Development Laboratory (EDL) Platform
Standalone ThreadingHTTPServer + REST API + Static Frontend Host.
Shah & Anchor Kutchhi Engineering College — Developed by Dr. Rohan Borgalli.
"""

import csv
import io
import json
import mimetypes
import os
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import edl_ai
import edl_database as db
from edl_curriculum import MINDSET_TRAITS, MODULES, SAKEC_DEPARTMENTS, get_module

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")


class EDLRequestHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format, *args):
        pass

    def _send_json(self, status: int, data: dict):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.end_headers()
        self.wfile.write(body)

    def _send_bytes(self, status: int, body: bytes, content_type: str, extra_headers: dict | None = None):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length") or "0")
        if length <= 0:
            return {}
        raw = self.rfile.read(min(length, 2_000_000))
        try:
            return json.loads(raw.decode("utf-8"))
        except Exception:
            return {}

    def _current_user(self) -> dict | None:
        auth = self.headers.get("Authorization") or ""
        token = ""
        if auth.lower().startswith("bearer "):
            token = auth[7:].strip()
        if not token:
            qs = parse_qs(urlparse(self.path).query)
            token = (qs.get("token") or [""])[0]
        payload = db.verify_token(token)
        if not payload:
            return None
        return db.get_user_by_id(payload["uid"])

    def _effective_ai_config(self, body: dict) -> dict:
        platform_cfg = db.get_platform_ai_settings(include_secret=True)
        override = body.get("ai_config")
        if isinstance(override, dict) and override.get("provider"):
            if platform_cfg.get("allow_student_byok", True) or override.get("provider") == "builtin":
                merged = {
                    "provider": override.get("provider"),
                    "base_url": override.get("base_url") or platform_cfg.get("base_url", ""),
                    "model": override.get("model") or "",
                    "api_key": override.get("api_key") or "",
                }
                # If student selected platform's provider without typing their own key, use platform key
                if not merged["api_key"] and merged["provider"] == platform_cfg.get("provider"):
                    merged["api_key"] = platform_cfg.get("api_key", "")
                if not merged["model"] and merged["provider"] == platform_cfg.get("provider"):
                    merged["model"] = platform_cfg.get("model", "")
                return merged
        return platform_cfg

    def do_OPTIONS(self):
        self._send_json(200, {"ok": True})

    def do_GET(self):
        try:
            self._handle_get()
        except Exception as e:
            traceback.print_exc()
            self._send_json(500, {"error": f"Server error: {str(e)}"})

    def do_POST(self):
        try:
            self._handle_post()
        except Exception as e:
            traceback.print_exc()
            self._send_json(500, {"error": f"Server error: {str(e)}"})

    def _handle_get(self):
        parsed = urlparse(self.path)
        path = parsed.path
        qs = parse_qs(parsed.query)

        if path == "/health":
            db.ensure_db()
            return self._send_json(200, {"status": "ok", "platform": "SAKEC SY EDL Platform", "database": db.db_backend_info()})

        if path == "/api/edl/meta":
            return self._send_json(
                200,
                {
                    "college": "Shah & Anchor Kutchhi Engineering College",
                    "developer": "Dr. Rohan Borgalli",
                    "program": "Second Year (SY) Entrepreneurship Development Laboratory",
                    "departments": SAKEC_DEPARTMENTS,
                    "traits": MINDSET_TRAITS,
                    "total_modules": len(MODULES),
                    "platform_ai": db.get_platform_ai_settings(include_secret=False),
                },
            )

        if path == "/api/edl/me":
            user = self._current_user()
            if not user:
                return self._send_json(401, {"error": "Authentication required."})
            return self._send_json(200, {"user": user})

        if path == "/api/edl/dashboard":
            user = self._current_user()
            if not user:
                return self._send_json(401, {"error": "Authentication required."})
            return self._send_json(200, db.get_student_dashboard(user["id"]))

        if path.startswith("/api/edl/modules/") and path.count("/") == 4:
            user = self._current_user()
            if not user:
                return self._send_json(401, {"error": "Authentication required."})
            try:
                mod_id = int(path.rsplit("/", 1)[-1])
            except ValueError:
                return self._send_json(400, {"error": "Invalid module ID."})
            mod = get_module(mod_id)
            if not mod:
                return self._send_json(404, {"error": "Module not found."})
            state = db.get_module_state(user["id"], mod_id, user["role"])
            if state is None:
                return self._send_json(403, {"error": "Complete all 3 Mastery Gates in the previous module to unlock this module."})
            # Strip answer keys before sending to frontend
            safe_mod = dict(mod)
            safe_mod["mcqs"] = [{"q": m["q"], "options": m["options"]} for m in mod["mcqs"]]
            safe_mod["sjt"] = {"scenario": mod["sjt"]["scenario"], "options": mod["sjt"]["options"]}
            return self._send_json(200, {"module": safe_mod, "state": state})

        if path == "/api/edl/leaderboard":
            user = self._current_user()
            if not user:
                return self._send_json(401, {"error": "Authentication required."})
            dept = (qs.get("department") or [""])[0]
            return self._send_json(200, {"leaderboard": db.get_leaderboard(dept)})

        if path == "/api/edl/admin/users":
            user = self._current_user()
            if not user or user["role"] not in ("admin", "faculty"):
                return self._send_json(403, {"error": "Faculty or Admin access required."})
            dept = (qs.get("department") or [""])[0]
            role_f = (qs.get("role") or [""])[0]
            return self._send_json(200, db.admin_list_all_users(dept, role_f))

        if path.startswith("/api/edl/admin/users/") and path.endswith("/progress"):
            user = self._current_user()
            if not user or user["role"] not in ("admin", "faculty"):
                return self._send_json(403, {"error": "Faculty or Admin access required."})
            parts = path.strip("/").split("/")
            if len(parts) == 6:
                try:
                    tid = int(parts[4])
                except ValueError:
                    return self._send_json(400, {"error": "Invalid user ID."})
                detail = db.admin_get_user_progress_detail(tid)
                if not detail:
                    return self._send_json(404, {"error": "User not found."})
                return self._send_json(200, detail)

        if path == "/api/edl/admin/students":
            user = self._current_user()
            if not user or user["role"] not in ("admin", "faculty"):
                return self._send_json(403, {"error": "Faculty or Admin access required."})
            dept = (qs.get("department") or [""])[0]
            return self._send_json(200, db.get_admin_students_overview(dept))

        if path == "/api/edl/admin/export-csv":
            user = self._current_user()
            if not user or user["role"] not in ("admin", "faculty"):
                return self._send_json(403, {"error": "Faculty or Admin access required."})
            dept = (qs.get("department") or [""])[0]
            data = db.get_admin_students_overview(dept)
            buf = io.StringIO()
            writer = csv.writer(buf)
            writer.writerow([
                "Student Name", "Username", "PRN", "Department", "Division",
                "Innovation Rank", "Total XP", "Modules Mastered (of 10)",
                "Gamified Labs Done", "Reflections Cleared", "Avg Mindset Index (/100)",
            ])
            for s in data["students"]:
                writer.writerow([
                    s["full_name"], s["username"], s["prn"], s["department"], s["division"],
                    s["rank_title"], s["xp"], s["modules_completed"] or 0,
                    s["games_completed"] or 0, s["reflections_passed"] or 0, s["avg_mindset"],
                ])
            csv_bytes = buf.getvalue().encode("utf-8")
            return self._send_bytes(
                200,
                csv_bytes,
                "text/csv; charset=utf-8",
                {"Content-Disposition": 'attachment; filename="SAKEC_SY_EDL_Progress_Report.csv"'},
            )

        # Serve static frontend files
        rel = "index.html" if path in ("/", "") else path.lstrip("/")
        safe_path = os.path.normpath(os.path.join(STATIC_DIR, rel))
        if not safe_path.startswith(STATIC_DIR) or not os.path.isfile(safe_path):
            safe_path = os.path.join(STATIC_DIR, "index.html")
        ctype, _ = mimetypes.guess_type(safe_path)
        with open(safe_path, "rb") as f:
            content = f.read()
        return self._send_bytes(200, content, ctype or "application/octet-stream")

    def _handle_post(self):
        parsed = urlparse(self.path)
        path = parsed.path
        body = self._read_json()

        if path == "/api/edl/register":
            user, err = db.register_student(
                body.get("username", ""),
                body.get("password", ""),
                body.get("full_name", ""),
                body.get("department", ""),
                body.get("prn", ""),
                body.get("division", "A"),
            )
            if err:
                return self._send_json(400, {"error": err})
            token = db.create_token(user["id"], user["username"], user["role"])
            return self._send_json(200, {"token": token, "user": user})

        if path == "/api/edl/login":
            user = db.authenticate_user(body.get("username", ""), body.get("password", ""))
            if not user:
                return self._send_json(401, {"error": "Invalid username or password."})
            token = db.create_token(user["id"], user["username"], user["role"])
            return self._send_json(200, {"token": token, "user": user})

        user = self._current_user()
        if not user:
            return self._send_json(401, {"error": "Authentication required."})

        if path == "/api/edl/ai-test":
            cfg = self._effective_ai_config(body)
            return self._send_json(200, edl_ai.test_connection(cfg))

        if path == "/api/edl/admin/users/create":
            if user["role"] != "admin":
                return self._send_json(403, {"error": "Only Admin can add users."})
            created, err = db.admin_create_user(
                body.get("username", ""),
                body.get("password", ""),
                body.get("full_name", ""),
                body.get("role", "student"),
                body.get("department", ""),
                body.get("prn", ""),
                body.get("division", "A"),
            )
            if err:
                return self._send_json(400, {"error": err})
            return self._send_json(200, {"created": True, "user": created})

        if path == "/api/edl/admin/users/password":
            if user["role"] != "admin":
                return self._send_json(403, {"error": "Only Admin can update user passwords."})
            try:
                tid = int(body.get("user_id"))
            except Exception:
                return self._send_json(400, {"error": "Valid user_id is required."})
            ok, err = db.admin_update_user_password(tid, body.get("new_password", ""))
            if not ok:
                return self._send_json(400, {"error": err})
            return self._send_json(200, {"updated": True})

        if path == "/api/edl/admin/users/delete":
            if user["role"] != "admin":
                return self._send_json(403, {"error": "Only Admin can delete users."})
            try:
                tid = int(body.get("user_id"))
            except Exception:
                return self._send_json(400, {"error": "Valid user_id is required."})
            ok, err = db.admin_delete_user(tid, user["id"])
            if not ok:
                return self._send_json(400, {"error": err})
            return self._send_json(200, {"deleted": True})

        if path == "/api/edl/admin/ai-settings":
            if user["role"] != "admin":
                return self._send_json(403, {"error": "Only Admin (Dr. Rohan Borgalli) can update platform-wide LLM settings."})
            saved = db.save_platform_ai_settings(body)
            return self._send_json(200, {"saved": True, "platform_ai": saved})

        # Module-scoped endpoints: /api/edl/modules/<id>/<action>
        parts = path.strip("/").split("/")
        if len(parts) == 5 and parts[0] == "api" and parts[1] == "edl" and parts[2] == "modules":
            try:
                mod_id = int(parts[3])
            except ValueError:
                return self._send_json(400, {"error": "Invalid module ID."})
            action = parts[4]
            mod = get_module(mod_id)
            if not mod:
                return self._send_json(404, {"error": "Module not found."})
            state = db.get_module_state(user["id"], mod_id, user["role"])
            if state is None:
                return self._send_json(403, {"error": "This module is currently locked."})

            if action == "gamified":
                payload = body.get("payload")
                if not isinstance(payload, dict) or not any(str(v).strip() for v in payload.values()):
                    return self._send_json(400, {"error": "Please fill in the gamified hands-on challenge before saving."})
                res = db.save_gamified_artifact(user["id"], mod_id, payload)
                return self._send_json(200, res)

            if action == "tutor":
                question = (body.get("question") or "").strip()
                if not question:
                    return self._send_json(400, {"error": "Please enter a question for the AI Tutor."})
                cfg = self._effective_ai_config(body)
                db.append_ai_chat(user["id"], mod_id, "user", question, "")
                res = edl_ai.ask_module_tutor(mod, question, state["chats"], cfg)
                db.append_ai_chat(user["id"], mod_id, "assistant", res["reply"], res["provider"])
                return self._send_json(200, res)

            if action == "mcq":
                answers = body.get("answers")
                if not isinstance(answers, list) or len(answers) != len(mod["mcqs"]):
                    return self._send_json(400, {"error": "Please answer all scenario questions."})
                correct = 0
                details = []
                for idx, q in enumerate(mod["mcqs"]):
                    chosen = answers[idx]
                    is_right = chosen == q["answer"]
                    if is_right:
                        correct += 1
                    details.append({
                        "index": idx,
                        "correct": is_right,
                        "correct_index": q["answer"],
                        "explanation": q["explanation"],
                    })
                score_pct = round((correct / len(mod["mcqs"])) * 100)
                passed = score_pct >= 75
                prog = db.record_mcq_attempt(user["id"], mod_id, score_pct, passed)
                return self._send_json(
                    200,
                    {
                        "correct_count": correct,
                        "total": len(mod["mcqs"]),
                        "score_pct": score_pct,
                        "passed": passed,
                        "details": details,
                        **prog,
                    },
                )

            if action == "reflection":
                entry_text = (body.get("entry_text") or "").strip()
                followup_answer = (body.get("followup_answer") or "").strip()
                cfg = self._effective_ai_config(body)
                ev = edl_ai.evaluate_reflection(mod, entry_text, followup_answer, cfg)
                if ev["stage"] == "too_short":
                    return self._send_json(200, ev)
                prev_q = (state.get("reflection") or {}).get("followup_question", "")
                fq = ev.get("followup_question") or prev_q
                prog = db.save_reflection_result(
                    user["id"],
                    mod_id,
                    entry_text,
                    fq,
                    followup_answer,
                    ev["rubric"],
                    ev["score"],
                    ev["feedback"],
                    ev["passed"],
                )
                return self._send_json(200, {**ev, "followup_question": fq, **prog})

            if action == "sjt":
                best_idx = body.get("best")
                worst_idx = body.get("worst")
                if best_idx is None or worst_idx is None or best_idx == worst_idx:
                    return self._send_json(400, {"error": "Select one BEST response and one different WORST response."})
                sjt = mod["sjt"]
                best_ok = best_idx == sjt["best"]
                worst_ok = worst_idx == sjt["worst"]
                passed = best_ok and worst_ok
                boost = 10 if passed else 0
                prog = db.record_sjt_attempt(user["id"], mod_id, mod["trait"], passed, boost)
                return self._send_json(
                    200,
                    {
                        "passed": passed,
                        "best_ok": best_ok,
                        "worst_ok": worst_ok,
                        "expected_best": sjt["best"],
                        "expected_worst": sjt["worst"],
                        "explanation": sjt["explanation"],
                        "trait": mod["trait"],
                        **prog,
                    },
                )

        return self._send_json(404, {"error": "Endpoint not found."})


def run_server():
    db.ensure_db()
    port = int(os.environ.get("PORT", "8080"))
    server = ThreadingHTTPServer(("0.0.0.0", port), EDLRequestHandler)
    info = db.db_backend_info()
    print(f"SAKEC SY EDL Platform running on http://0.0.0.0:{port} (DB: {info['label']} — {info['host']})")
    server.serve_forever()


if __name__ == "__main__":
    run_server()
