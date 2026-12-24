# Shah & Anchor Kutchhi Engineering College
## Second Year (SY) Entrepreneurship Development Laboratory (EDL) Platform
**Developed by Dr. Rohan Borgalli**

A standalone, gamified, AI-mentored learning platform built for **Second Year (SY) Engineering students** across all 8 SAKEC departments — backed by **Supabase Cloud PostgreSQL** (with automatic local SQLite fallback for offline testing).

---

## Why Render + Supabase Is Recommended Over Streamlit
| Criterion | Render + Supabase (Recommended) | Streamlit Community Cloud |
| :--- | :--- | :--- |
| **UI/UX Polish** | Custom SAKEC Navy & Gold split-screen login, SVG Mindset Radar, live simulators, zero full-page flicker. | Widget-constrained layout; every click triggers a full Python script rerun. |
| **Concurrency (500–800 SY Students)** | Multi-threaded HTTP API + Supabase PostgreSQL handles whole lab batches smoothly. | Shared single-process Python state lags under simultaneous student submissions. |
| **Cloud Database Persistence** | Free **Supabase PostgreSQL** (500 MB) persists all SY student progress, XP, reflections & leaderboard permanently across Render restarts. | Ephemeral container filesystem; local files reset on sleep/reboot. |
| **PARAM Shavak & Multi-LLM Routing** | Clean REST proxy for SAKEC PARAM Shavak, Groq, Gemini, OpenAI, and Offline Built-in AI. | Slower rerun loops during API calls; harder to isolate admin vs. student keys. |

---

## Step-by-Step Deployment: Supabase + Render (5 Minutes)

### Step 1: Create Your Free Supabase Cloud Database
1. Go to [supabase.com](https://supabase.com) and click **New Project** (choose Mumbai `ap-south-1` region for lowest latency in Mumbai!).
2. Set a strong Database Password and save it safely.
3. Once the project is ready, click **Connect** (top bar) → **ORMs / Connection String** → select **Session Pooler** (IPv4-compatible — **important for Render Free Tier**!).
4. Copy the URI, which looks like:
   ```text
   postgresql://postgres.<project-ref>:<YOUR_DB_PASSWORD>@aws-0-ap-south-1.pooler.supabase.com:5432/postgres
   ```
   *(If your password has special characters like `@` or `#`, URL-encode them, e.g., `@` → `%40`.)*
5. *(Optional)* All 7 tables (`edl_users`, `edl_settings`, `edl_module_progress`, `edl_gamified_artifacts`, `edl_reflections`, `edl_mindset_scores`, `edl_ai_chats`) are **auto-created on first server startup**, or you can paste `supabase_schema.sql` into Supabase → **SQL Editor** to inspect/create them manually.

### Step 2: Deploy on Render
1. Push the `sakec_sy_edl_platform` folder to a GitHub repository.
2. On [render.com](https://render.com), click **New + → Blueprint** (uses `render.yaml`) or **Web Service**:
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt && python3 -m py_compile edl_server.py edl_database.py edl_ai.py edl_curriculum.py`
   - **Start Command:** `python3 edl_server.py`
   - **Health Check Path:** `/health`
3. Under **Environment Variables**, add:
   - `DATABASE_URL` = *(paste your Supabase Session Pooler URI from Step 1)*
4. Deploy! Open `/health` or sign in as Admin → **Faculty & Admin** and verify the green badge **`☁️ Supabase Cloud PostgreSQL`** is active.

### Step 3: Run Locally (Optional)
- **With Supabase:** `export DATABASE_URL="postgresql://..." && python3 edl_server.py`
- **Offline Local Fallback (SQLite):** `python3 edl_server.py` → open `http://localhost:8080`

---

## Connecting SAKEC PARAM Shavak Deployed LLM
1. Sign in as Admin (`rohan.borgalli` / `SakecEDL@2026`).
2. Go to **AI Engine → LLM Provider → PARAM Shavak Deployed LLM (SAKEC On-Premise)**.
3. Enter your PARAM Shavak server URL (works with both **Ollama** `http://<host>:11434/v1` and **vLLM / OpenAI-compatible** `https://<host>/v1`).
4. Leave Model Name blank for automatic model discovery, or specify e.g. `llama3.3:70b` / `qwen2.5:32b`.
5. Click **Test Live Connection**, then click **Admin: Save as Platform-Wide Default**.

## Default Accounts
- **Admin:** `rohan.borgalli` / `SakecEDL@2026`
- **Faculty Mentor:** `faculty.edl` / `SakecFac@2026`
- **Demo SY Student:** `sy.student` / `SakecSY@2026`
