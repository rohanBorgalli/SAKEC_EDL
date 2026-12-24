/* SAKEC SY EDL Platform — Frontend Application Logic
 * Shah & Anchor Kutchhi Engineering College | Developed by Dr. Rohan Borgalli
 */

const STATE = {
  token: localStorage.getItem("sakec_edl_token") || "",
  user: null,
  meta: null,
  dashboard: null,
  activeModuleId: 1,
  activeModule: null,
  activeModuleState: null,
  localAi: JSON.parse(localStorage.getItem("sakec_edl_ai_cfg") || "null"),
  aiMode: "platform",
};

function esc(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

async function api(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  if (STATE.token) headers["Authorization"] = "Bearer " + STATE.token;
  const res = await fetch(path, { ...options, headers });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || `Request failed (${res.status})`);
  return data;
}

function getEffectiveAiPayload() {
  if (STATE.localAi && STATE.localAi.provider) return STATE.localAi;
  return undefined;
}

/* ==================== BOOTSTRAP ==================== */
async function init() {
  try {
    STATE.meta = await api("/api/edl/meta");
    populateDepartmentSelects(STATE.meta.departments || []);
  } catch (e) {
    console.error("Meta load failed:", e);
  }

  if (STATE.token) {
    try {
      await loadDashboard();
      enterApp();
      return;
    } catch (_) {
      STATE.token = "";
      localStorage.removeItem("sakec_edl_token");
    }
  }
  document.getElementById("authScreen").classList.remove("hidden");
  document.getElementById("appShell").classList.add("hidden");
}

function populateDepartmentSelects(depts) {
  const opts = depts.map((d) => `<option value="${esc(d)}">${esc(d)}</option>`).join("");
  const reg = document.getElementById("regDept");
  const addDept = document.getElementById("addDept");
  const lb = document.getElementById("lbDeptFilter");
  const adm = document.getElementById("adminDeptFilter");
  if (reg) reg.innerHTML = opts;
  if (addDept) addDept.innerHTML = opts;
  if (lb) lb.innerHTML = `<option value="">All 8 SAKEC Departments</option>` + opts;
  if (adm) adm.innerHTML = `<option value="">All 8 SAKEC Departments</option>` + opts;
}

/* ==================== AUTH ==================== */
function switchAuthTab(tab) {
  const isLogin = tab === "login";
  document.getElementById("tabLogin").classList.toggle("active", isLogin);
  document.getElementById("tabRegister").classList.toggle("active", !isLogin);
  document.getElementById("loginForm").classList.toggle("hidden", !isLogin);
  document.getElementById("registerForm").classList.toggle("hidden", isLogin);
  document.getElementById("loginError").classList.add("hidden");
  document.getElementById("regError").classList.add("hidden");
}

async function handleLogin(ev) {
  ev.preventDefault();
  const errEl = document.getElementById("loginError");
  errEl.classList.add("hidden");
  try {
    const data = await api("/api/edl/login", {
      method: "POST",
      body: JSON.stringify({
        username: document.getElementById("loginUsername").value,
        password: document.getElementById("loginPassword").value,
      }),
    });
    STATE.token = data.token;
    localStorage.setItem("sakec_edl_token", data.token);
    await loadDashboard();
    enterApp();
  } catch (e) {
    errEl.textContent = e.message;
    errEl.classList.remove("hidden");
  }
}

async function handleRegister(ev) {
  ev.preventDefault();
  const errEl = document.getElementById("regError");
  errEl.classList.add("hidden");
  try {
    const data = await api("/api/edl/register", {
      method: "POST",
      body: JSON.stringify({
        full_name: document.getElementById("regName").value,
        department: document.getElementById("regDept").value,
        prn: document.getElementById("regPrn").value,
        division: document.getElementById("regDiv").value,
        username: document.getElementById("regUsername").value,
        password: document.getElementById("regPassword").value,
      }),
    });
    STATE.token = data.token;
    localStorage.setItem("sakec_edl_token", data.token);
    await loadDashboard();
    enterApp();
  } catch (e) {
    errEl.textContent = e.message;
    errEl.classList.remove("hidden");
  }
}

function logout() {
  STATE.token = "";
  STATE.user = null;
  localStorage.removeItem("sakec_edl_token");
  document.getElementById("appShell").classList.add("hidden");
  document.getElementById("authScreen").classList.remove("hidden");
}

function enterApp() {
  document.getElementById("authScreen").classList.add("hidden");
  document.getElementById("appShell").classList.remove("hidden");
  const isStaff = STATE.user && (STATE.user.role === "admin" || STATE.user.role === "faculty");
  const isAdmin = STATE.user && STATE.user.role === "admin";
  document.getElementById("navAdmin").classList.toggle("hidden", !isStaff);
  document.getElementById("btnSavePlatformAi").classList.toggle("hidden", !isAdmin);
  document.getElementById("btnToggleAddUser").classList.toggle("hidden", !isAdmin);
  syncAiSettingsForm();
  showView("journey");
}

/* ==================== NAVIGATION ==================== */
function showView(name) {
  ["journey", "module", "ai", "leaderboard", "admin"].forEach((v) => {
    const el = document.getElementById("view-" + v);
    if (el) el.classList.toggle("hidden", v !== name);
  });
  document.querySelectorAll(".nav-pill").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.view === name);
  });
  if (name === "journey") loadDashboard();
  if (name === "module" && !STATE.activeModule) openModule(STATE.activeModuleId || 1);
  if (name === "ai") syncAiSettingsForm();
  if (name === "leaderboard") loadLeaderboard();
  if (name === "admin") loadAdminAnalytics();
}

/* ==================== DASHBOARD & MINDSET RADAR ==================== */
async function loadDashboard() {
  const data = await api("/api/edl/dashboard");
  STATE.dashboard = data;
  STATE.user = data.user;

  document.getElementById("headerXp").textContent = `${data.user.xp} XP • ${data.user.rank_title}`;
  document.getElementById("dashWelcome").textContent = `Hello, ${data.user.full_name}`;
  document.getElementById("dashDept").textContent = `${data.user.department} • SY Division ${data.user.division || "A"} • PRN: ${data.user.prn || "—"}`;
  document.getElementById("statXp").textContent = data.user.xp;
  document.getElementById("statMods").textContent = `${data.completed_count} / ${data.total_modules}`;
  document.getElementById("statRank").textContent = data.user.rank_title;
  const pct = Math.round((data.completed_count / data.total_modules) * 100);
  document.getElementById("dashProgressFill").style.width = `${pct}%`;

  const hint = document.getElementById("pathUnlockHint");
  if (hint) {
    hint.textContent = data.user.role === "student"
      ? "Pass all 3 Mastery Gates in each module to unlock the next"
      : "Faculty/Admin Preview Mode: all 10 modules are open for you (SY Students unlock modules sequentially)";
  }

  const badgeStrip = document.getElementById("badgeStrip");
  badgeStrip.innerHTML = data.badges.length
    ? data.badges.map((b) => `<span class="xp-pill">🏅 ${esc(b.badge)}</span>`).join("")
    : `<span style="font-size:0.8rem; color:rgba(255,255,255,0.72);">Complete Module 1 Mastery Gates to earn your first Innovation Badge!</span>`;

  renderMindsetRadar(data.mindset_radar || []);
  renderModulesGrid(data.modules || []);
}

function renderMindsetRadar(traits) {
  const size = 280;
  const cx = size / 2;
  const cy = size / 2;
  const maxR = 92;
  const n = traits.length || 6;

  let rings = "";
  [0.33, 0.66, 1].forEach((rFrac) => {
    const pts = traits.map((_, i) => {
      const ang = (Math.PI * 2 * i) / n - Math.PI / 2;
      return `${(cx + Math.cos(ang) * maxR * rFrac).toFixed(1)},${(cy + Math.sin(ang) * maxR * rFrac).toFixed(1)}`;
    }).join(" ");
    rings += `<polygon points="${pts}" fill="none" stroke="#e2e8f0" stroke-width="1.2" />`;
  });

  let axes = "";
  let labels = "";
  const dataPts = traits.map((t, i) => {
    const ang = (Math.PI * 2 * i) / n - Math.PI / 2;
    const x2 = cx + Math.cos(ang) * maxR;
    const y2 = cy + Math.sin(ang) * maxR;
    axes += `<line x1="${cx}" y1="${cy}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="#cbd5e1" stroke-width="1" />`;

    const lx = cx + Math.cos(ang) * (maxR + 24);
    const ly = cy + Math.sin(ang) * (maxR + 20);
    const shortLbl = t.label.split(" ")[0];
    labels += `<text x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#132e57">${esc(shortLbl)} (${t.score})</text>`;

    const valR = maxR * (Math.max(10, Math.min(100, t.score)) / 100);
    return `${(cx + Math.cos(ang) * valR).toFixed(1)},${(cy + Math.sin(ang) * valR).toFixed(1)}`;
  }).join(" ");

  document.getElementById("mindsetRadarSvg").innerHTML = `
    <svg viewBox="0 0 ${size} ${size}" width="100%" height="auto" aria-label="6-Axis Entrepreneurial Mindset Radar">
      ${rings}
      ${axes}
      <polygon points="${dataPts}" fill="rgba(217, 155, 38, 0.32)" stroke="#0b1f3a" stroke-width="2.2" />
      ${labels}
    </svg>
  `;
}

function renderModulesGrid(modules) {
  const grid = document.getElementById("modulesGrid");
  grid.innerHTML = modules.map((m) => {
    const cls = m.completed ? "completed" : (m.unlocked ? "" : "locked");
    const statusHtml = m.completed
      ? `<span class="mod-status status-done">✓ Mastered</span>`
      : m.unlocked
      ? `<span class="mod-status status-open">Unlocked • +${m.xp_reward} XP</span>`
      : `<span class="mod-status status-lock">🔒 Locked</span>`;

    return `
      <div class="mod-card ${cls}" onclick="${m.unlocked ? `openModule(${m.id})` : `alertLocked(${m.id})`}">
        <div>
          <div class="mod-top">
            <span class="mod-code">${esc(m.code)}</span>
            ${statusHtml}
          </div>
          <h4>${esc(m.title)}</h4>
          <p>${esc(m.subtitle)}</p>
        </div>
        <div>
          <div class="gate-pills">
            <span class="gate-pill ${m.gamified_done ? "pass" : ""}">🎮 Lab</span>
            <span class="gate-pill ${m.mcq_passed ? "pass" : ""}">✓ MCQ</span>
            <span class="gate-pill ${m.reflection_passed ? "pass" : ""}">✓ Reflect</span>
            <span class="gate-pill ${m.sjt_passed ? "pass" : ""}">✓ Mindset</span>
          </div>
        </div>
      </div>
    `;
  }).join("");
}

function alertLocked(modId) {
  alert(`Module ${modId} is locked! Complete Gate 1 (MCQs), Gate 2 (AI Reflection), and Gate 3 (Mindset SJT) in Module ${modId - 1} to unlock it.`);
}

/* ==================== MODULE STUDIO ==================== */
async function openModule(modId) {
  try {
    const data = await api(`/api/edl/modules/${modId}`);
    STATE.activeModuleId = modId;
    STATE.activeModule = data.module;
    STATE.activeModuleState = data.state;
    renderActiveModule();
    showView("module");
    switchModuleTab("theory");
  } catch (e) {
    alert(e.message);
  }
}

function switchModuleTab(tab) {
  ["theory", "game", "tutor", "mcq", "gates"].forEach((t) => {
    const el = document.getElementById("mtab-" + t);
    if (el) el.classList.toggle("hidden", t !== tab);
  });
  document.querySelectorAll(".studio-tab").forEach((b) => {
    b.classList.toggle("active", b.dataset.mtab === tab);
  });
}

function renderActiveModule() {
  const m = STATE.activeModule;
  const st = STATE.activeModuleState;
  const p = st.progress;

  document.getElementById("modBannerCode").textContent = `${m.code} • Badge: ${m.badge} • +${m.xp_reward} XP on Mastery`;
  document.getElementById("modBannerTitle").textContent = m.title;
  document.getElementById("modBannerSub").textContent = m.subtitle;
  document.getElementById("modPolicyPill").textContent = m.policy_anchor;

  document.getElementById("theoryContainer").innerHTML = (m.theory || [])
    .map((t) => `<div class="theory-block"><h4>${esc(t.heading)}</h4><p>${esc(t.body)}</p></div>`)
    .join("");
  document.getElementById("examplesContainer").innerHTML = (m.real_world_examples || [])
    .map((e) => `<div class="example-card"><h5>🌍 ${esc(e.title)}</h5><p>${esc(e.story)}</p></div>`)
    .join("");

  const g = m.gamified_lab;
  document.getElementById("gameTitle").textContent = g.title;
  document.getElementById("gameInstructions").textContent = g.instructions;
  renderInteractiveSimulator(g.type);

  const savedArt = st.gamified_artifact || {};
  document.getElementById("gameFieldsContainer").innerHTML = (g.fields || [])
    .map((f) => `
      <div class="form-group">
        <label for="gf_${esc(f.key)}">${esc(f.label)}</label>
        <textarea id="gf_${esc(f.key)}" rows="2" placeholder="${esc(f.placeholder || "")}">${esc(savedArt[f.key] || "")}</textarea>
      </div>
    `).join("");
  document.getElementById("gameStatus").innerHTML = p.gamified_done
    ? `<div class="alert alert-success">✓ Gamified Hands-On Quest completed &amp; saved! You can update your entry anytime.</div>`
    : "";

  const isByok = Boolean(STATE.localAi && STATE.localAi.provider);
  const activeProv = isByok ? STATE.localAi.provider : (STATE.dashboard?.platform_ai?.provider || "builtin");
  document.getElementById("tutorEngineBadge").textContent = isByok
    ? `Your Key: ${activeProv.toUpperCase()}`
    : `Platform LLM: ${activeProv.toUpperCase()}`;
  renderTutorChats(st.chats || []);

  const mcqBadge = document.getElementById("mcqStatusBadge");
  mcqBadge.textContent = p.mcq_passed ? `✓ Cleared (${p.mcq_score}%)` : "Pending (Need ≥75%)";
  mcqBadge.className = "mod-status " + (p.mcq_passed ? "status-done" : "status-open");
  document.getElementById("mcqContainer").innerHTML = (m.mcqs || []).map((q, qi) => `
    <div class="mcq-card">
      <div style="font-weight:700; color:#0b1f3a;">Q${qi + 1}. ${esc(q.q)}</div>
      ${q.options.map((opt, oi) => `
        <label class="mcq-opt">
          <input type="radio" name="mcq_${qi}" value="${oi}" required />
          <span>${esc(opt)}</span>
        </label>
      `).join("")}
      <div id="mcqExp_${qi}"></div>
    </div>
  `).join("");
  document.getElementById("mcqResult").innerHTML = "";

  const reflBadge = document.getElementById("reflStatusBadge");
  reflBadge.textContent = p.reflection_passed ? `✓ Cleared (${p.reflection_score}/20)` : "Pending (2-Turn Socratic)";
  reflBadge.className = "mod-status " + (p.reflection_passed ? "status-done" : "status-open");
  document.getElementById("reflPromptBox").innerHTML = `<h5>Reflection Prompt</h5><p>${esc(m.reflection_prompt)}</p>`;
  const refl = st.reflection;
  document.getElementById("reflEntry").value = refl ? refl.entry_text : "";
  document.getElementById("reflFollowupAns").value = refl ? refl.followup_answer : "";
  if (refl && refl.followup_question) {
    document.getElementById("reflFollowupWrap").classList.remove("hidden");
    document.getElementById("reflFollowupQ").textContent = refl.followup_question;
  } else {
    document.getElementById("reflFollowupWrap").classList.add("hidden");
  }
  document.getElementById("reflResult").innerHTML = refl && refl.feedback
    ? renderRubricHtml(refl.rubric || {}, refl.score, refl.feedback, refl.passed)
    : "";

  const sjtBadge = document.getElementById("sjtStatusBadge");
  sjtBadge.textContent = p.sjt_passed ? "✓ Cleared" : "Pending";
  sjtBadge.className = "mod-status " + (p.sjt_passed ? "status-done" : "status-open");
  document.getElementById("sjtScenarioBox").innerHTML = `<h4>Startup Dilemma</h4><p>${esc(m.sjt.scenario)}</p>`;
  const letters = ["A", "B", "C", "D"];
  document.getElementById("sjtOptionsContainer").innerHTML = (m.sjt.options || [])
    .map((o, i) => `<div style="padding:9px 12px; background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px; margin-bottom:8px; font-size:0.88rem;"><strong>${letters[i]}.</strong> ${esc(o)}</div>`)
    .join("");
  const selOpts = (m.sjt.options || []).map((_, i) => `<option value="${i}">Option ${letters[i]}</option>`).join("");
  document.getElementById("sjtBest").innerHTML = selOpts;
  document.getElementById("sjtWorst").innerHTML = selOpts;
  if ((m.sjt.options || []).length > 1) document.getElementById("sjtWorst").value = "1";
  document.getElementById("sjtResult").innerHTML = "";
}

function renderInteractiveSimulator(gameType) {
  const mount = document.getElementById("interactiveSimMount");
  if (gameType === "tam_calculator") {
    mount.innerHTML = `
      <div class="sim-widget">
        <strong>🧮 Interactive Live TAM / SAM / SOM Market Sizer (INR)</strong>
        <div class="form-row-2" style="margin-top:10px;">
          <div><label>Target Annual Customers (Total India)</label><input id="simTotalUsers" type="number" value="500000" oninput="calcTamSim()" /></div>
          <div><label>Annual Price per Customer (₹)</label><input id="simArpu" type="number" value="1200" oninput="calcTamSim()" /></div>
          <div><label>Serviceable Region % (SAM)</label><input id="simSamPct" type="number" value="15" oninput="calcTamSim()" /></div>
          <div><label>Year-1 Realistic Capture % of SAM (SOM)</label><input id="simSomPct" type="number" value="3" oninput="calcTamSim()" /></div>
        </div>
        <div id="tamSimOut" class="sim-output"></div>
      </div>
    `;
    calcTamSim();
  } else if (gameType === "unit_econ_sim") {
    mount.innerHTML = `
      <div class="sim-widget">
        <strong>📊 Interactive Startup Unit Economics &amp; Runway Simulator (INR)</strong>
        <div class="form-row-2" style="margin-top:10px;">
          <div><label>Customer Acquisition Cost — CAC (₹)</label><input id="simCac" type="number" value="450" oninput="calcUnitSim()" /></div>
          <div><label>Monthly Gross Margin per User (₹)</label><input id="simMargin" type="number" value="180" oninput="calcUnitSim()" /></div>
          <div><label>Avg Customer Retention (Months)</label><input id="simMonths" type="number" value="10" oninput="calcUnitSim()" /></div>
          <div><label>Monthly Burn (₹) vs. Grant/Seed (₹)</label><input id="simBurn" type="number" value="60000" oninput="calcUnitSim()" /></div>
        </div>
        <div id="unitSimOut" class="sim-output"></div>
      </div>
    `;
    calcUnitSim();
  } else {
    mount.innerHTML = "";
  }
}

function calcTamSim() {
  const u = Number(document.getElementById("simTotalUsers")?.value || 0);
  const p = Number(document.getElementById("simArpu")?.value || 0);
  const samP = Number(document.getElementById("simSamPct")?.value || 0) / 100;
  const somP = Number(document.getElementById("simSomPct")?.value || 0) / 100;
  const tam = u * p;
  const sam = tam * samP;
  const som = sam * somP;
  const fmt = (n) => "₹" + (n >= 1e7 ? (n / 1e7).toFixed(2) + " Cr" : (n / 1e5).toFixed(2) + " Lakh");
  document.getElementById("tamSimOut").innerHTML = `
    <div class="sim-metric"><div class="k">TAM (Total Market)</div><div class="v">${fmt(tam)}</div></div>
    <div class="sim-metric"><div class="k">SAM (Serviceable)</div><div class="v">${fmt(sam)}</div></div>
    <div class="sim-metric"><div class="k">SOM (Year-1 Target)</div><div class="v">${fmt(som)}</div></div>
  `;
}

function calcUnitSim() {
  const cac = Math.max(1, Number(document.getElementById("simCac")?.value || 1));
  const margin = Number(document.getElementById("simMargin")?.value || 0);
  const months = Number(document.getElementById("simMonths")?.value || 0);
  const burn = Math.max(1, Number(document.getElementById("simBurn")?.value || 1));
  const ltv = margin * months;
  const ratio = (ltv / cac).toFixed(2);
  const payback = margin > 0 ? (cac / margin).toFixed(1) + " mos" : "N/A";
  const runway = (500000 / burn).toFixed(1) + " mos (on ₹5L grant)";
  document.getElementById("unitSimOut").innerHTML = `
    <div class="sim-metric"><div class="k">LTV</div><div class="v">₹${ltv.toLocaleString("en-IN")}</div></div>
    <div class="sim-metric"><div class="k">LTV : CAC Ratio</div><div class="v" style="color:${Number(ratio) >= 3 ? "#059669" : "#dc2626"};">${ratio}x</div></div>
    <div class="sim-metric"><div class="k">CAC Payback</div><div class="v">${payback}</div></div>
    <div class="sim-metric"><div class="k">Runway Estimate</div><div class="v">${runway}</div></div>
  `;
}

async function saveGamifiedLab(ev) {
  ev.preventDefault();
  const payload = {};
  (STATE.activeModule.gamified_lab.fields || []).forEach((f) => {
    payload[f.key] = (document.getElementById("gf_" + f.key)?.value || "").trim();
  });
  try {
    const res = await api(`/api/edl/modules/${STATE.activeModuleId}/gamified`, {
      method: "POST",
      body: JSON.stringify({ payload }),
    });
    document.getElementById("headerXp").textContent = `${res.xp} XP • ${res.rank_title}`;
    document.getElementById("gameStatus").innerHTML = `
      <div class="alert alert-success">
        🎉 Challenge saved! ${res.xp_awarded ? `You earned <strong>+${res.xp_awarded} XP</strong>!` : "Updated successfully."}
      </div>
    `;
  } catch (e) {
    document.getElementById("gameStatus").innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  }
}

/* ==================== AI TUTOR ==================== */
function renderTutorChats(chats) {
  const box = document.getElementById("tutorChatBox");
  if (!chats.length) {
    box.innerHTML = `<div class="chat-msg assistant">👋 Hi! I'm your SAKEC AI Startup Mentor for <strong>${esc(STATE.activeModule.code)}: ${esc(STATE.activeModule.title)}</strong>. Ask me any doubt or click a quick prompt above!</div>`;
    return;
  }
  box.innerHTML = chats.map((c) => `
    <div class="chat-msg ${c.role === "user" ? "user" : "assistant"}">${esc(c.content)}</div>
  `).join("");
  box.scrollTop = box.scrollHeight;
}

function quickTutor(q) {
  document.getElementById("tutorInput").value = q;
  sendTutorMessage({ preventDefault() {} });
}

async function sendTutorMessage(ev) {
  ev.preventDefault();
  const input = document.getElementById("tutorInput");
  const q = input.value.trim();
  if (!q) return;
  input.value = "";
  const box = document.getElementById("tutorChatBox");
  box.innerHTML += `<div class="chat-msg user">${esc(q)}</div>`;
  const thinkingId = "think_" + Date.now();
  box.innerHTML += `<div id="${thinkingId}" class="chat-msg assistant">Thinking with AI Mentor...</div>`;
  box.scrollTop = box.scrollHeight;
  try {
    const res = await api(`/api/edl/modules/${STATE.activeModuleId}/tutor`, {
      method: "POST",
      body: JSON.stringify({ question: q, ai_config: getEffectiveAiPayload() }),
    });
    const el = document.getElementById(thinkingId);
    if (el) el.innerHTML = `${esc(res.reply)}<div style="font-size:0.72rem; color:#64748b; margin-top:6px;">Powered by ${esc(res.provider)} (${esc(res.model)})</div>`;
    box.scrollTop = box.scrollHeight;
  } catch (e) {
    const el = document.getElementById(thinkingId);
    if (el) el.textContent = "Error: " + e.message;
  }
}

/* ==================== GATE 1: MCQs ==================== */
async function submitMcqs(ev) {
  ev.preventDefault();
  const mcqs = STATE.activeModule.mcqs || [];
  const answers = mcqs.map((_, i) => {
    const checked = document.querySelector(`input[name="mcq_${i}"]:checked`);
    return checked ? Number(checked.value) : -1;
  });
  try {
    const res = await api(`/api/edl/modules/${STATE.activeModuleId}/mcq`, {
      method: "POST",
      body: JSON.stringify({ answers }),
    });
    res.details.forEach((d) => {
      const expEl = document.getElementById(`mcqExp_${d.index}`);
      if (expEl) {
        expEl.innerHTML = `<div class="alert ${d.correct ? "alert-success" : "alert-warn"}">${d.correct ? "✓ Correct!" : "✗ Review:"} ${esc(d.explanation)}</div>`;
      }
    });
    document.getElementById("headerXp").textContent = `${res.xp} XP • ${res.rank_title}`;
    const unlockMsg = res.unlocked_next ? ` 🚀 <strong>Module ${res.unlocked_next} is now UNLOCKED!</strong>` : "";
    document.getElementById("mcqResult").innerHTML = `
      <div class="alert ${res.passed ? "alert-success" : "alert-warn"}">
        Score: <strong>${res.correct_count}/${res.total} (${res.score_pct}%)</strong> —
        ${res.passed ? "Gate 1 Cleared!" : "Score 75%+ to clear Gate 1. Review the explanations above and retry!"}
        ${unlockMsg}
      </div>
    `;
    if (res.passed) {
      const badge = document.getElementById("mcqStatusBadge");
      badge.textContent = `✓ Cleared (${res.score_pct}%)`;
      badge.className = "mod-status status-done";
    }
  } catch (e) {
    document.getElementById("mcqResult").innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  }
}

/* ==================== GATE 2: AI REFLECTION ==================== */
function renderRubricHtml(rubric, score, feedback, passed) {
  const bars = Object.entries(rubric || {}).map(([k, v]) => `
    <div class="rubric-item">
      <div style="display:flex; justify-content:space-between; font-size:0.78rem; font-weight:600;">
        <span>${esc(k)}</span><span>${v}/5</span>
      </div>
      <div class="rubric-bar"><div style="width:${(v / 5) * 100}%;"></div></div>
    </div>
  `).join("");
  return `
    <div class="alert ${passed ? "alert-success" : "alert-warn"}">
      <strong>AI Evaluation (${score}/20):</strong> ${esc(feedback)}
    </div>
    <div class="rubric-grid">${bars}</div>
  `;
}

async function submitReflection() {
  const entry_text = document.getElementById("reflEntry").value.trim();
  const followup_answer = document.getElementById("reflFollowupAns").value.trim();
  const btn = document.getElementById("reflSubmitBtn");
  btn.disabled = true;
  btn.textContent = "Evaluating with AI Mentor...";
  try {
    const res = await api(`/api/edl/modules/${STATE.activeModuleId}/reflection`, {
      method: "POST",
      body: JSON.stringify({ entry_text, followup_answer, ai_config: getEffectiveAiPayload() }),
    });
    if (res.xp !== undefined) {
      document.getElementById("headerXp").textContent = `${res.xp} XP • ${res.rank_title}`;
    }
    if (res.followup_question) {
      document.getElementById("reflFollowupWrap").classList.remove("hidden");
      document.getElementById("reflFollowupQ").textContent = res.followup_question;
    }
    const unlockBanner = res.unlocked_next
      ? `<div class="alert alert-success">🎉 <strong>All 3 Mastery Gates Cleared! Module ${res.unlocked_next} is now UNLOCKED!</strong></div>`
      : "";
    document.getElementById("reflResult").innerHTML =
      renderRubricHtml(res.rubric, res.score, res.feedback, res.passed) + unlockBanner;

    if (res.passed) {
      const badge = document.getElementById("reflStatusBadge");
      badge.textContent = `✓ Cleared (${res.score}/20)`;
      badge.className = "mod-status status-done";
    }
  } catch (e) {
    document.getElementById("reflResult").innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  } finally {
    btn.disabled = false;
    btn.textContent = "Evaluate Reflection with AI";
  }
}

/* ==================== GATE 3: MINDSET SJT ==================== */
async function submitSjt() {
  const best = Number(document.getElementById("sjtBest").value);
  const worst = Number(document.getElementById("sjtWorst").value);
  try {
    const res = await api(`/api/edl/modules/${STATE.activeModuleId}/sjt`, {
      method: "POST",
      body: JSON.stringify({ best, worst }),
    });
    document.getElementById("headerXp").textContent = `${res.xp} XP • ${res.rank_title}`;
    const unlockMsg = res.unlocked_next
      ? `<br/>🚀 <strong>All 3 Mastery Gates Cleared! Module ${res.unlocked_next} is now UNLOCKED!</strong>`
      : "";
    document.getElementById("sjtResult").innerHTML = `
      <div class="alert ${res.passed ? "alert-success" : "alert-warn"}">
        <strong>${res.passed ? "✓ Mindset Gate Cleared (+10 Mindset Boost)!" : "Not quite — try again!"}</strong><br/>
        ${esc(res.explanation)}${unlockMsg}
      </div>
    `;
    if (res.passed) {
      const badge = document.getElementById("sjtStatusBadge");
      badge.textContent = "✓ Cleared";
      badge.className = "mod-status status-done";
    }
  } catch (e) {
    document.getElementById("sjtResult").innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  }
}

/* ==================== AI ENGINE SETTINGS (AVAILABLE LLM vs OWN API KEY) ==================== */
function syncAiSettingsForm() {
  const plat = STATE.dashboard?.platform_ai || STATE.meta?.platform_ai || { provider: "builtin", base_url: "" };
  document.getElementById("platformAiSummary").textContent = `Available Platform LLM: ${(plat.provider || "builtin").toUpperCase()}${plat.model ? " (" + plat.model + ")" : ""}`;
  const hasLocal = Boolean(STATE.localAi && STATE.localAi.provider);
  const isAdmin = Boolean(STATE.user && STATE.user.role === "admin");

  document.getElementById("aiProvider").value = (hasLocal ? STATE.localAi.provider : plat.provider) || "groq";
  document.getElementById("aiModel").value = (hasLocal ? STATE.localAi.model : plat.model) || "";
  document.getElementById("aiBaseUrl").value = (hasLocal ? STATE.localAi.base_url : plat.base_url) || "http://10.10.1.50:11434/v1";
  document.getElementById("aiApiKey").value = (hasLocal && STATE.localAi.api_key) || "";
  onProviderChange();
  setAiMode(hasLocal ? "byok" : "platform", isAdmin);
}

function setAiMode(mode, forceShowFieldsForAdmin = false) {
  STATE.aiMode = mode;
  const isByok = mode === "byok";
  const isAdmin = forceShowFieldsForAdmin || Boolean(STATE.user && STATE.user.role === "admin");

  document.getElementById("modeCardPlatform").style.borderColor = isByok ? "#e2e8f0" : "#0b1f3a";
  document.getElementById("modeCardByok").style.borderColor = isByok ? "#0b1f3a" : "#e2e8f0";
  document.getElementById("modeBadgePlatform").textContent = isByok ? "Available" : "Selected";
  document.getElementById("modeBadgePlatform").className = "mod-status " + (isByok ? "status-open" : "status-done");
  document.getElementById("modeBadgeByok").textContent = isByok ? "Selected" : "Optional";
  document.getElementById("modeBadgeByok").className = "mod-status " + (isByok ? "status-done" : "status-open");

  // Students only see API key inputs when choosing BYOK; Admin always sees them to configure Platform-Wide Default
  document.getElementById("aiConfigFields").classList.toggle("hidden", !isByok && !isAdmin);
  document.getElementById("btnUsePlatformNow").classList.toggle("hidden", isByok);
  document.getElementById("btnSaveMyByok").classList.toggle("hidden", !isByok);
}

function onProviderChange() {
  const p = document.getElementById("aiProvider").value;
  document.getElementById("aiBaseUrlGroup").classList.toggle("hidden", p !== "param_shavak" && p !== "custom");
  document.getElementById("aiKeyGroup").classList.toggle("hidden", p === "builtin");
}

function collectAiForm() {
  return {
    provider: document.getElementById("aiProvider").value,
    model: document.getElementById("aiModel").value.trim(),
    base_url: document.getElementById("aiBaseUrl").value.trim(),
    api_key: document.getElementById("aiApiKey").value.trim(),
  };
}

function usePlatformAiNow() {
  STATE.localAi = null;
  localStorage.removeItem("sakec_edl_ai_cfg");
  const plat = STATE.dashboard?.platform_ai || { provider: "builtin" };
  document.getElementById("aiTestResult").innerHTML = `<div class="alert alert-success">✓ Switched to <strong>Available Platform LLM (${esc((plat.provider || "builtin").toUpperCase())})</strong>. No personal API key required!</div>`;
}

function saveLocalAiConfig() {
  STATE.localAi = collectAiForm();
  localStorage.setItem("sakec_edl_ai_cfg", JSON.stringify(STATE.localAi));
  document.getElementById("aiTestResult").innerHTML = `<div class="alert alert-success">✓ Your personal API key settings are active for this browser! Provider: <strong>${esc(STATE.localAi.provider.toUpperCase())}</strong>.</div>`;
}

async function testAiConnection() {
  const box = document.getElementById("aiTestResult");
  box.innerHTML = `<div class="alert alert-warn">Testing connection...</div>`;
  try {
    const payload = STATE.aiMode === "byok" || (STATE.user && STATE.user.role === "admin")
      ? { ai_config: collectAiForm() }
      : {};
    const res = await api("/api/edl/ai-test", {
      method: "POST",
      body: JSON.stringify(payload),
    });
    if (res.ok) {
      box.innerHTML = `<div class="alert alert-success">✓ Connected to <strong>${esc(res.provider)}</strong> (${esc(res.model)})<br/>Reply: ${esc(res.reply)}</div>`;
    } else {
      box.innerHTML = `<div class="alert alert-error">✗ Connection failed (${esc(res.provider)}): ${esc(res.error)}</div>`;
    }
  } catch (e) {
    box.innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  }
}

async function savePlatformAiConfig() {
  const box = document.getElementById("aiTestResult");
  try {
    const res = await api("/api/edl/admin/ai-settings", {
      method: "POST",
      body: JSON.stringify(collectAiForm()),
    });
    if (STATE.dashboard) STATE.dashboard.platform_ai = res.platform_ai;
    STATE.localAi = null;
    localStorage.removeItem("sakec_edl_ai_cfg");
    syncAiSettingsForm();
    box.innerHTML = `<div class="alert alert-success">✓ Platform-wide Available LLM updated for all SAKEC SY students!</div>`;
  } catch (e) {
    box.innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  }
}

/* ==================== LEADERBOARD ==================== */
async function loadLeaderboard() {
  const dept = document.getElementById("lbDeptFilter").value;
  const q = dept ? `?department=${encodeURIComponent(dept)}` : "";
  const data = await api("/api/edl/leaderboard" + q);
  document.getElementById("lbBody").innerHTML = (data.leaderboard || []).map((r, idx) => `
    <tr>
      <td><strong>#${idx + 1}</strong></td>
      <td>${esc(r.full_name)}</td>
      <td>${esc(r.department)}</td>
      <td>${esc(r.division)}</td>
      <td>${esc(r.rank_title)}</td>
      <td>${r.modules_completed || 0} / 10</td>
      <td><strong>${r.xp} XP</strong></td>
    </tr>
  `).join("") || `<tr><td colspan="7" style="text-align:center; color:#64748b;">No SY students found for this filter yet.</td></tr>`;
}

/* ==================== FACULTY & ADMIN: USER MANAGEMENT & PROGRESS ==================== */
function toggleAddUserForm() {
  const box = document.getElementById("adminAddUserBox");
  box.classList.toggle("hidden");
  document.getElementById("adminAddUserMsg").innerHTML = "";
}

async function handleAdminCreateUser(ev) {
  ev.preventDefault();
  const msg = document.getElementById("adminAddUserMsg");
  msg.innerHTML = "";
  try {
    const res = await api("/api/edl/admin/users/create", {
      method: "POST",
      body: JSON.stringify({
        full_name: document.getElementById("addFullName").value,
        role: document.getElementById("addRole").value,
        department: document.getElementById("addDept").value,
        prn: document.getElementById("addPrn").value,
        division: document.getElementById("addDiv").value,
        username: document.getElementById("addUsername").value,
        password: document.getElementById("addPassword").value,
      }),
    });
    document.getElementById("adminAddUserForm").reset();
    document.getElementById("addDiv").value = "A";
    msg.innerHTML = `<div class="alert alert-success">✓ Created ${esc(res.user.role)} account <strong>@${esc(res.user.username)}</strong> (${esc(res.user.full_name)}).</div>`;
    loadAdminAnalytics();
  } catch (e) {
    msg.innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  }
}

async function adminResetPassword(userId, username) {
  const newPwd = prompt(`Enter new password for @${username} (minimum 6 characters):`);
  if (newPwd === null) return;
  if (newPwd.length < 6) {
    alert("Password must be at least 6 characters.");
    return;
  }
  const msg = document.getElementById("adminActionMsg");
  try {
    await api("/api/edl/admin/users/password", {
      method: "POST",
      body: JSON.stringify({ user_id: userId, new_password: newPwd }),
    });
    msg.innerHTML = `<div class="alert alert-success">✓ Password updated successfully for <strong>@${esc(username)}</strong>.</div>`;
  } catch (e) {
    msg.innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  }
}

async function adminDeleteUser(userId, username) {
  if (!confirm(`Delete user @${username} and all their progress records permanently?`)) return;
  const msg = document.getElementById("adminActionMsg");
  try {
    await api("/api/edl/admin/users/delete", {
      method: "POST",
      body: JSON.stringify({ user_id: userId }),
    });
    msg.innerHTML = `<div class="alert alert-success">✓ Deleted user <strong>@${esc(username)}</strong>.</div>`;
    document.getElementById("adminProgressDetail").classList.add("hidden");
    loadAdminAnalytics();
  } catch (e) {
    msg.innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  }
}

async function adminViewProgress(userId) {
  const panel = document.getElementById("adminProgressDetail");
  panel.classList.remove("hidden");
  panel.innerHTML = "Loading detailed progress...";
  try {
    const d = await api(`/api/edl/admin/users/${userId}/progress`);
    const u = d.user;
    const mindsetPills = (d.mindset || [])
      .map((t) => `<span class="gate-pill pass">${esc(t.label)}: <strong>${t.score}/100</strong></span>`)
      .join(" ");
    const modRows = (d.modules || []).map((m) => `
      <tr>
        <td><strong>${esc(m.code)}</strong> — ${esc(m.title)}</td>
        <td>${m.completed ? "✅ Mastered" : (m.unlocked ? "🔓 Open" : "🔒 Locked")}</td>
        <td>${m.gamified_done ? "✓ Done" : "—"}</td>
        <td>${m.mcq_passed ? `✓ ${m.mcq_score}%` : `${m.mcq_score || 0}%`}</td>
        <td>${m.reflection_passed ? `✓ ${m.reflection_score}/20` : `${m.reflection_score || 0}/20`}</td>
        <td>${m.sjt_passed ? "✓ Passed" : "—"}</td>
        <td style="font-size:0.78rem; color:#475569;">${esc(m.reflection_excerpt || "—")}</td>
      </tr>
    `).join("");

    panel.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
        <div>
          <h4 style="color:#0b1f3a;">Progress Report: ${esc(u.full_name)} (@${esc(u.username)})</h4>
          <div style="font-size:0.82rem; color:#64748b;">${esc(u.department)} &bull; PRN: ${esc(u.prn || "—")} &bull; ${esc(u.rank_title)} (${u.xp} XP)</div>
        </div>
        <button class="btn btn-outline btn-sm" onclick="document.getElementById('adminProgressDetail').classList.add('hidden')">Close</button>
      </div>
      <div style="display:flex; flex-wrap:wrap; gap:6px; margin-bottom:14px;">${mindsetPills}</div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Module</th>
              <th>Status</th>
              <th>Gamified Lab</th>
              <th>Gate 1: MCQ</th>
              <th>Gate 2: Reflection</th>
              <th>Gate 3: Mindset</th>
              <th>Latest Reflection Excerpt</th>
            </tr>
          </thead>
          <tbody>${modRows}</tbody>
        </table>
      </div>
    `;
    panel.scrollIntoView({ behavior: "smooth", block: "nearest" });
  } catch (e) {
    panel.innerHTML = `<div class="alert alert-error">${esc(e.message)}</div>`;
  }
}

async function loadAdminAnalytics() {
  const dept = document.getElementById("adminDeptFilter").value;
  const roleF = document.getElementById("adminRoleFilter").value;
  const params = new URLSearchParams();
  if (dept) params.set("department", dept);
  if (roleF) params.set("role", roleF);
  const qs = params.toString() ? "?" + params.toString() : "";

  const data = await api("/api/edl/admin/users" + qs);
  const dbBadge = document.getElementById("adminDbBadge");
  if (dbBadge && data.db_info) {
    const isCloud = data.db_info.backend === "postgres";
    dbBadge.textContent = (isCloud ? "☁️ " : "💾 ") + data.db_info.label;
    dbBadge.className = "mod-status " + (isCloud ? "status-done" : "status-open");
  }

  document.getElementById("adminDeptCards").innerHTML = (data.departments_summary || []).map((d) => `
    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:12px; padding:12px 14px;">
      <div style="font-size:0.78rem; color:#64748b; font-weight:600;">${esc(d.department)}</div>
      <div style="font-size:1.15rem; font-weight:800; color:#0b1f3a; margin-top:4px;">${d.student_count} SY Students &bull; ${d.avg_xp} Avg XP</div>
    </div>
  `).join("");

  const isAdmin = Boolean(STATE.user && STATE.user.role === "admin");
  const myId = STATE.user ? STATE.user.id : -1;

  document.getElementById("adminBody").innerHTML = (data.users || []).map((s) => {
    const roleTag = s.role === "admin"
      ? `<span class="mod-status status-done">ADMIN</span>`
      : s.role === "faculty"
      ? `<span class="mod-status status-open">FACULTY</span>`
      : `<span class="mod-status status-lock">SY STUDENT</span>`;
    const adminBtns = isAdmin
      ? `<button class="btn btn-outline btn-sm" onclick="adminResetPassword(${s.id}, '${esc(s.username)}')">Password</button> ` +
        (s.id !== myId
          ? `<button class="btn btn-outline btn-sm" style="color:#dc2626; border-color:#fecaca;" onclick="adminDeleteUser(${s.id}, '${esc(s.username)}')">Delete</button>`
          : "")
      : "";
    return `
      <tr>
        <td><strong>${esc(s.full_name)}</strong> ${roleTag}<div style="font-size:0.76rem; color:#64748b;">@${esc(s.username)}</div></td>
        <td>${esc(s.prn || "—")}</td>
        <td>${esc(s.department)} (Div ${esc(s.division)})</td>
        <td>${esc(s.rank_title)}<div style="font-size:0.76rem; color:#b47b14; font-weight:700;">${s.xp} XP</div></td>
        <td>${s.modules_completed || 0} / 10</td>
        <td>${s.games_completed || 0} labs &bull; ${s.reflections_passed || 0} refl</td>
        <td><strong>${s.avg_mindset} / 100</strong></td>
        <td style="white-space:nowrap;">
          <button class="btn btn-primary btn-sm" onclick="adminViewProgress(${s.id})">Progress</button>
          ${adminBtns}
        </td>
      </tr>
    `;
  }).join("") || `<tr><td colspan="8" style="text-align:center; color:#64748b;">No users found for this filter.</td></tr>`;
}

function downloadAdminCsv() {
  const dept = document.getElementById("adminDeptFilter").value;
  const url = `/api/edl/admin/export-csv?token=${encodeURIComponent(STATE.token)}${dept ? "&department=" + encodeURIComponent(dept) : ""}`;
  window.open(url, "_blank");
}

window.addEventListener("DOMContentLoaded", init);
