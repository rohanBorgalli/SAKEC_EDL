"""
SAKEC Second Year (SY) Entrepreneurship Development Laboratory (EDL) Platform
Multi-Provider LLM Engine:
  - PARAM Shavak Deployed LLM (SAKEC On-Premise OpenAI-compatible / Ollama)
  - Groq (with automatic live /models discovery)
  - Google Gemini (with automatic live /v1beta/models discovery)
  - OpenAI (gpt-4o-mini / gpt-4o / custom)
  - Custom OpenAI-Compatible Endpoint
  - Built-in Offline SAKEC AI Tutor & Socratic Reflection Evaluator
Pure Python 3 stdlib (zero pip dependencies).
Developed by Dr. Rohan Borgalli — Shah & Anchor Kutchhi Engineering College.
"""

import json
import re
import ssl
import urllib.error
import urllib.request

DEFAULT_HEADERS = {
    "User-Agent": "SAKEC-SY-EDL-Platform/1.0 (Shah & Anchor Kutchhi Engineering College)",
    "Accept": "application/json",
    "Content-Type": "application/json",
}


def _http_json(url: str, payload: dict | None = None, headers: dict | None = None, timeout: int = 25) -> tuple[int, dict | None, str | None]:
    req_headers = dict(DEFAULT_HEADERS)
    if headers:
        req_headers.update(headers)
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=req_headers, method="POST" if data is not None else "GET")
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(raw), None
    except urllib.error.HTTPError as e:
        body = ""
        try:
            body = e.read().decode("utf-8", errors="replace")[:500]
        except Exception:
            pass
        return e.code, None, f"HTTP {e.code}: {body}"
    except Exception as e:
        return 0, None, str(e)


def _discover_openai_models(base_url: str, api_key: str = "") -> list[str]:
    base = base_url.rstrip("/")
    headers = {}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    # Try /models (OpenAI / Groq / vLLM / Ollama /v1)
    models_url = base + "/models" if not base.endswith("/models") else base
    status, data, _ = _http_json(models_url, payload=None, headers=headers, timeout=10)
    if status == 200 and isinstance(data, dict) and isinstance(data.get("data"), list):
        ids = [m.get("id", "") for m in data["data"] if m.get("id")]
        return ids
    # Try Ollama native /api/tags
    root = base.replace("/v1", "").rstrip("/")
    status, data, _ = _http_json(root + "/api/tags", payload=None, headers=headers, timeout=8)
    if status == 200 and isinstance(data, dict) and isinstance(data.get("models"), list):
        return [m.get("name", "") for m in data["models"] if m.get("name")]
    return []


def _discover_gemini_models(api_key: str) -> list[str]:
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    status, data, _ = _http_json(url, payload=None, timeout=10)
    if status != 200 or not isinstance(data, dict):
        return []
    out = []
    for m in data.get("models", []):
        methods = m.get("supportedGenerationMethods", [])
        name = (m.get("name") or "").replace("models/", "")
        if "generateContent" in methods and "gemini" in name.lower():
            out.append(name)
    # Prefer flash models first
    out.sort(key=lambda x: (0 if "flash" in x.lower() else 1, x))
    return out


def _call_openai_compat(base_url: str, api_key: str, model: str, system_prompt: str, messages: list[dict], provider_label: str) -> tuple[str | None, str, str | None]:
    base = base_url.rstrip("/")
    headers = {}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    chat_messages = [{"role": "system", "content": system_prompt}] + messages
    candidate_models = [model] if model else []
    if not candidate_models:
        discovered = _discover_openai_models(base, api_key)
        if provider_label == "groq":
            preferred = [m for m in discovered if any(k in m.lower() for k in ("llama-3.3", "llama-3.1", "qwen", "gemma"))]
            candidate_models = preferred[:3] or discovered[:3] or ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"]
        elif provider_label == "openai":
            candidate_models = ["gpt-4o-mini", "gpt-4o"]
        else:
            candidate_models = discovered[:3] or ["llama3.1:8b", "qwen2.5:14b"]

    chat_url = base if base.endswith("/chat/completions") else f"{base}/chat/completions"
    last_err = None
    for m in candidate_models:
        status, data, err = _http_json(
            chat_url,
            payload={"model": m, "messages": chat_messages, "temperature": 0.45, "max_tokens": 700},
            headers=headers,
            timeout=30,
        )
        if status == 200 and data:
            try:
                content = data["choices"][0]["message"]["content"].strip()
                if content:
                    return content, m, None
            except Exception:
                pass
        last_err = err or f"Empty response from {m}"
        # If configured model failed on Groq/PARAM Shavak, try auto-discovery once
        if model and len(candidate_models) == 1:
            discovered = _discover_openai_models(base, api_key)
            for alt in discovered[:2]:
                if alt != m:
                    candidate_models.append(alt)

    # Native Ollama /api/chat fallback specifically for PARAM Shavak
    if provider_label == "param_shavak":
        ollama_root = base.replace("/v1/chat/completions", "").replace("/v1", "").rstrip("/")
        ollama_url = f"{ollama_root}/api/chat"
        m = candidate_models[0] if candidate_models else "llama3.1:8b"
        status, data, err = _http_json(
            ollama_url,
            payload={"model": m, "messages": chat_messages, "stream": False},
            headers=headers,
            timeout=30,
        )
        if status == 200 and isinstance(data, dict):
            msg = (data.get("message") or {}).get("content", "").strip()
            if msg:
                return msg, m, None
        last_err = err or last_err

    return None, candidate_models[0] if candidate_models else "", last_err


def _call_gemini(api_key: str, model: str, system_prompt: str, messages: list[dict]) -> tuple[str | None, str, str | None]:
    if not api_key:
        return None, model or "gemini", "Missing Gemini API key."
    candidates = [model] if model else []
    if not candidates:
        discovered = _discover_gemini_models(api_key)
        candidates = discovered[:3] or ["gemini-2.5-flash", "gemini-2.0-flash-lite"]

    contents = []
    for msg in messages:
        role = "model" if msg["role"] == "assistant" else "user"
        contents.append({"role": role, "parts": [{"text": msg["content"]}]})

    payload = {
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "contents": contents,
        "generationConfig": {"temperature": 0.45, "maxOutputTokens": 700},
    }

    last_err = None
    tried = set()
    i = 0
    while i < len(candidates):
        m = candidates[i].replace("models/", "")
        i += 1
        if m in tried:
            continue
        tried.add(m)
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
        status, data, err = _http_json(url, payload=payload, timeout=25)
        if status == 200 and data:
            try:
                parts = data["candidates"][0]["content"]["parts"]
                text = "".join(p.get("text", "") for p in parts).strip()
                if text:
                    return text, m, None
            except Exception:
                pass
        last_err = err or f"Empty Gemini response for {m}"
        if model and len(tried) == 1:
            for alt in _discover_gemini_models(api_key)[:3]:
                if alt not in tried:
                    candidates.append(alt)

    return None, model or "gemini", last_err


def _call_single_provider(provider: str, api_key: str, model: str, base_url: str, system_prompt: str, messages: list[dict]) -> tuple[str | None, str, str, str | None]:
    if provider == "builtin":
        return None, "builtin", "sakec-edl-offline-v1", None
    if provider == "param_shavak":
        if not base_url:
            return None, "param_shavak", model, "Please enter the SAKEC PARAM Shavak LLM server URL (e.g., http://10.10.1.50:11434/v1)."
        text, used_model, err = _call_openai_compat(base_url, api_key, model, system_prompt, messages, "param_shavak")
        return text, "param_shavak", used_model, err
    if provider == "groq":
        if not api_key:
            return None, "groq", model, "Missing Groq API key."
        text, used_model, err = _call_openai_compat("https://api.groq.com/openai/v1", api_key, model, system_prompt, messages, "groq")
        return text, "groq", used_model, err
    if provider == "openai":
        if not api_key:
            return None, "openai", model, "Missing OpenAI API key."
        text, used_model, err = _call_openai_compat("https://api.openai.com/v1", api_key, model, system_prompt, messages, "openai")
        return text, "openai", used_model, err
    if provider == "gemini":
        text, used_model, err = _call_gemini(api_key, model, system_prompt, messages)
        return text, "gemini", used_model, err
    if provider == "custom":
        if not base_url:
            return None, "custom", model, "Missing Custom OpenAI-compatible Base URL."
        text, used_model, err = _call_openai_compat(base_url, api_key, model, system_prompt, messages, "custom")
        return text, "custom", used_model, err
    return None, "builtin", "sakec-edl-offline-v1", None


def call_llm(cfg: dict, system_prompt: str, messages: list[dict]) -> tuple[str | None, str, str, str | None]:
    """
    Returns (text_or_None, provider_used, model_used, error_or_None).
    Automatically fails over across configured Render Environment keys (Groq <-> Gemini <-> OpenAI)
    if the primary provider hits a rate limit or transient error.
    """
    provider = (cfg.get("provider") or "builtin").strip().lower()
    api_key = (cfg.get("api_key") or "").strip()
    model = (cfg.get("model") or "").strip()
    base_url = (cfg.get("base_url") or "").strip()

    text, used_prov, used_model, err = _call_single_provider(provider, api_key, model, base_url, system_prompt, messages)
    if text or provider == "builtin":
        return text, used_prov, used_model, err

    # Automatic failover across backup Render Environment keys (if present)
    fb_keys = cfg.get("env_fallback_keys") or {}
    fallback_order = ["groq", "gemini", "openai"]
    for alt in fallback_order:
        if alt == provider:
            continue
        alt_key = (fb_keys.get(alt) or "").strip()
        if not alt_key:
            continue
        alt_text, alt_prov, alt_model, alt_err = _call_single_provider(alt, alt_key, "", "", system_prompt, messages)
        if alt_text:
            return alt_text, alt_prov, alt_model, None
        err = f"{used_prov}: {err} | {alt_prov}: {alt_err}"

    return None, used_prov, used_model, err


def test_connection(cfg: dict) -> dict:
    provider = (cfg.get("provider") or "builtin").strip().lower()
    if provider == "builtin":
        return {
            "ok": True,
            "provider": "builtin",
            "model": "sakec-edl-offline-v1",
            "reply": "Built-in SAKEC Offline AI Tutor & Socratic Evaluator is active and ready for all Second Year (SY) modules.",
            "available_models": ["sakec-edl-offline-v1"],
        }
    text, used_prov, used_model, err = call_llm(
        cfg,
        "You are the SAKEC SY Entrepreneurship Development Lab AI assistant. Reply in one crisp sentence confirming you are online.",
        [{"role": "user", "content": "Confirm connection for Shah & Anchor Kutchhi Engineering College SY EDL platform."}],
    )
    if text:
        return {"ok": True, "provider": used_prov, "model": used_model, "reply": text}
    return {"ok": False, "provider": used_prov, "model": used_model, "error": err or "Connection failed."}


def _offline_tutor_reply(module: dict, question: str) -> str:
    q = (question or "").lower()
    theory_blocks = module.get("theory", [])
    examples = module.get("real_world_examples", [])
    matched = None
    for block in theory_blocks:
        words = [w for w in re.findall(r"[a-z]{4,}", q)]
        score = sum(1 for w in words if w in (block["heading"] + " " + block["body"]).lower())
        if score > 0 and (matched is None or score > matched[0]):
            matched = (score, block)
    chosen = matched[1] if matched else (theory_blocks[0] if theory_blocks else {"heading": module["title"], "body": module["subtitle"]})
    ex = examples[0] if examples else None
    lines = [
        f"**{chosen['heading']}** ({module['code']}: {module['title']})",
        "",
        chosen["body"],
    ]
    if ex:
        lines.extend(["", f"**Real-World Example — {ex['title']}:** {ex['story']}"])
    lines.extend([
        "",
        f"**SY Engineering Tip:** Try applying this directly in the **{module['gamified_lab']['title']}** tab and notice how it connects to **{module['policy_anchor']}**.",
    ])
    return "\n".join(lines)


def ask_module_tutor(module: dict, question: str, history: list[dict], cfg: dict) -> dict:
    theory_summary = "\n".join(f"- {t['heading']}: {t['body']}" for t in module.get("theory", []))
    examples_summary = "\n".join(f"- {e['title']}: {e['story']}" for e in module.get("real_world_examples", []))
    system_prompt = (
        f"You are the SAKEC AI Startup Mentor for Second Year (SY) Engineering students at "
        f"Shah & Anchor Kutchhi Engineering College, Chembur, Mumbai.\n"
        f"Current Module: {module['code']} — {module['title']} ({module['subtitle']}).\n"
        f"Policy Anchor: {module['policy_anchor']}.\n"
        f"Module Theory:\n{theory_summary}\n"
        f"Real-World Examples:\n{examples_summary}\n"
        f"Rules: Be warm, practical, concise (120–180 words), and use Indian/Mumbai engineering examples where helpful. "
        f"Focus strictly on entrepreneurial mindset, hands-on venture building, and practical learning. Encourage entrepreneurial curiosity and hands-on testing."
    )
    msgs = [{"role": h["role"], "content": h["content"]} for h in history[-6:]] + [{"role": "user", "content": question}]
    text, used_prov, used_model, err = call_llm(cfg, system_prompt, msgs)
    if text:
        return {"reply": text, "provider": used_prov, "model": used_model, "fallback_used": False}
    return {
        "reply": _offline_tutor_reply(module, question),
        "provider": "builtin",
        "model": "sakec-edl-offline-v1",
        "fallback_used": used_prov != "builtin",
        "fallback_reason": err,
    }


def _offline_evaluate_reflection(module: dict, entry_text: str, followup_answer: str) -> dict:
    combined = (entry_text + " " + (followup_answer or "")).strip()
    words = re.findall(r"[a-zA-Z0-9']+", combined)
    word_count = len(words)
    lower = combined.lower()

    # Check domain keywords from module theory + reflection signals
    theory_text = " ".join(t["heading"] + " " + t["body"] for t in module.get("theory", [])).lower()
    domain_terms = set(re.findall(r"[a-z]{5,}", theory_text))
    overlap = len({w.lower() for w in words if len(w) >= 5 and w.lower() in domain_terms})

    has_example = any(k in lower for k in ("example", "campus", "mumbai", "student", "customer", "user", "problem", "clinic", "college", "app", "sensor", "shop", "team", "india"))
    has_self = any(k in lower for k in ("i ", "my ", "realized", "learned", "changed", "mindset", "thought", "believe", "mistake", "assumption"))
    has_action = any(k in lower for k in ("will ", "next", "test", "interview", "build", "talk to", "prototype", "validate", "try", "step", "week"))

    c1 = min(5, 2 + (1 if overlap >= 3 else 0) + (1 if overlap >= 6 else 0) + (1 if word_count >= 55 else 0))
    c2 = min(5, 2 + (2 if has_example else 0) + (1 if word_count >= 45 else 0))
    c3 = min(5, 2 + (2 if has_self else 0) + (1 if word_count >= 50 else 0))
    c4 = min(5, 2 + (2 if has_action else 0) + (1 if followup_answer and len(followup_answer.split()) >= 12 else 0))
    total = c1 + c2 + c3 + c4

    if not followup_answer:
        probe = (
            f"Good start on {module['code']}! To deepen your thinking: what is one concrete assumption in your reflection "
            f"that you could test this week with a real person around SAKEC or Mumbai, and what result would prove you wrong?"
        )
        return {
            "stage": "followup_needed",
            "score": total,
            "passed": False,
            "rubric": {
                "Conceptual Understanding": c1,
                "Real-World Application": c2,
                "Self-Awareness & Mindset": c3,
                "Actionable Next Step": c4,
            },
            "followup_question": probe,
            "feedback": (
                "Your reflection shows solid engagement with the module concepts. Answer the Socratic follow-up question below "
                "with a specific, testable action to complete Gate 2."
            ),
            "provider": "builtin",
            "model": "sakec-edl-offline-v1",
        }

    passed = total >= 14 and len(followup_answer.split()) >= 10
    feedback = (
        f"Well done! Your reflection and Socratic follow-up demonstrate clear growth in {module['title']}."
        if passed
        else "Add a bit more concrete detail—name a specific user, assumption, and testable step—then resubmit to unlock Gate 2."
    )
    return {
        "stage": "completed" if passed else "needs_revision",
        "score": total,
        "passed": passed,
        "rubric": {
            "Conceptual Understanding": c1,
            "Real-World Application": c2,
            "Self-Awareness & Mindset": c3,
            "Actionable Next Step": c4,
        },
        "followup_question": "",
        "feedback": feedback,
        "provider": "builtin",
        "model": "sakec-edl-offline-v1",
    }


def evaluate_reflection(module: dict, entry_text: str, followup_answer: str, cfg: dict) -> dict:
    entry_text = (entry_text or "").strip()
    followup_answer = (followup_answer or "").strip()

    if len(entry_text.split()) < 20:
        return {
            "stage": "too_short",
            "score": 0,
            "passed": False,
            "rubric": {
                "Conceptual Understanding": 0,
                "Real-World Application": 0,
                "Self-Awareness & Mindset": 0,
                "Actionable Next Step": 0,
            },
            "followup_question": "",
            "feedback": "Please write at least 20 words reflecting on what you learned, a real-world connection, and one step you would take next.",
            "provider": "validation",
            "model": "length-check",
        }

    if (cfg.get("provider") or "builtin").strip().lower() == "builtin":
        return _offline_evaluate_reflection(module, entry_text, followup_answer)

    if not followup_answer:
        sys_prompt = (
            "You are an empathetic, sharp Entrepreneurship Mentor evaluating a Second Year (SY) engineering student's "
            "Reflection Journal entry at Shah & Anchor Kutchhi Engineering College. "
            "Return STRICT JSON only (no markdown fences) with keys: "
            "conceptual (int 1-5), application (int 1-5), mindset (int 1-5), action (int 1-5), "
            "followup_question (1 specific Socratic probing question tailored to their answer), "
            "feedback (2 concise sentences of encouraging, concrete coaching). Focus strictly on mindset growth and practical entrepreneurial coaching."
        )
        user_msg = (
            f"Module: {module['code']} - {module['title']}\n"
            f"Reflection Prompt: {module['reflection_prompt']}\n"
            f"Student Entry: {entry_text}"
        )
    else:
        sys_prompt = (
            "You are an empathetic, sharp Entrepreneurship Mentor completing the 2-turn Socratic evaluation of a "
            "Second Year (SY) engineering student's Reflection Journal at Shah & Anchor Kutchhi Engineering College. "
            "Return STRICT JSON only (no markdown fences) with keys: "
            "conceptual (int 1-5), application (int 1-5), mindset (int 1-5), action (int 1-5), "
            "feedback (2-3 concise sentences summarizing their strength and next growth step). "
            "Pass threshold is total >= 14/20. Focus strictly on mindset growth and practical entrepreneurial coaching."
        )
        user_msg = (
            f"Module: {module['code']} - {module['title']}\n"
            f"Reflection Prompt: {module['reflection_prompt']}\n"
            f"Student Entry: {entry_text}\n"
            f"Student Socratic Follow-up Answer: {followup_answer}"
        )

    text, used_prov, used_model, err = call_llm(cfg, sys_prompt, [{"role": "user", "content": user_msg}])
    if text:
        try:
            cleaned = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.MULTILINE).strip()
            m = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
            parsed = json.loads(m.group(0) if m else cleaned)
            c1 = max(1, min(5, int(parsed.get("conceptual", 4))))
            c2 = max(1, min(5, int(parsed.get("application", 4))))
            c3 = max(1, min(5, int(parsed.get("mindset", 4))))
            c4 = max(1, min(5, int(parsed.get("action", 4))))
            total = c1 + c2 + c3 + c4
            if not followup_answer:
                return {
                    "stage": "followup_needed",
                    "score": total,
                    "passed": False,
                    "rubric": {
                        "Conceptual Understanding": c1,
                        "Real-World Application": c2,
                        "Self-Awareness & Mindset": c3,
                        "Actionable Next Step": c4,
                    },
                    "followup_question": parsed.get("followup_question") or "What is one concrete way you will test this insight with a real user this week?",
                    "feedback": parsed.get("feedback") or "Strong initial reflection. Answer the Socratic follow-up below to complete Gate 2.",
                    "provider": used_prov,
                    "model": used_model,
                }
            passed = total >= 14
            return {
                "stage": "completed" if passed else "needs_revision",
                "score": total,
                "passed": passed,
                "rubric": {
                    "Conceptual Understanding": c1,
                    "Real-World Application": c2,
                    "Self-Awareness & Mindset": c3,
                    "Actionable Next Step": c4,
                },
                "followup_question": "",
                "feedback": parsed.get("feedback") or ("Great Socratic depth—Gate 2 unlocked!" if passed else "Please deepen your concrete example and resubmit."),
                "provider": used_prov,
                "model": used_model,
            }
        except Exception:
            pass

    res = _offline_evaluate_reflection(module, entry_text, followup_answer)
    res["fallback_used"] = True
    res["fallback_reason"] = err
    return res
