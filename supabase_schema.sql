-- SAKEC Second Year (SY) Entrepreneurship Development Laboratory (EDL) Platform
-- Supabase Cloud PostgreSQL Schema (auto-created on startup, or run manually in Supabase SQL Editor)
-- Shah & Anchor Kutchhi Engineering College | Developed by Dr. Rohan Borgalli

CREATE TABLE IF NOT EXISTS edl_users (
    id SERIAL PRIMARY KEY,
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
);

CREATE TABLE IF NOT EXISTS edl_settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS edl_module_progress (
    user_id INTEGER NOT NULL REFERENCES edl_users(id) ON DELETE CASCADE,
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
    PRIMARY KEY (user_id, module_id)
);

CREATE TABLE IF NOT EXISTS edl_gamified_artifacts (
    user_id INTEGER NOT NULL REFERENCES edl_users(id) ON DELETE CASCADE,
    module_id INTEGER NOT NULL,
    payload_json TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    PRIMARY KEY (user_id, module_id)
);

CREATE TABLE IF NOT EXISTS edl_reflections (
    user_id INTEGER NOT NULL REFERENCES edl_users(id) ON DELETE CASCADE,
    module_id INTEGER NOT NULL,
    entry_text TEXT NOT NULL DEFAULT '',
    followup_question TEXT NOT NULL DEFAULT '',
    followup_answer TEXT NOT NULL DEFAULT '',
    rubric_json TEXT NOT NULL DEFAULT '{}',
    score INTEGER NOT NULL DEFAULT 0,
    feedback TEXT NOT NULL DEFAULT '',
    passed INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL,
    PRIMARY KEY (user_id, module_id)
);

CREATE TABLE IF NOT EXISTS edl_mindset_scores (
    user_id INTEGER NOT NULL REFERENCES edl_users(id) ON DELETE CASCADE,
    trait_key TEXT NOT NULL,
    score INTEGER NOT NULL DEFAULT 35,
    updated_at TEXT NOT NULL,
    PRIMARY KEY (user_id, trait_key)
);

CREATE TABLE IF NOT EXISTS edl_ai_chats (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES edl_users(id) ON DELETE CASCADE,
    module_id INTEGER NOT NULL,
    role TEXT NOT NULL,
    content TEXT NOT NULL,
    provider TEXT DEFAULT '',
    created_at TEXT NOT NULL
);
