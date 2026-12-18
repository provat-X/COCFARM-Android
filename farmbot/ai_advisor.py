"""Optional AI advisor: base analysis via a free Gemini API key.

Off by default. Set [ai] enabled = true and api_key in farmbot.toml
(free key: https://aistudio.google.com/apikey, no card needed).
Analysis runs on a background thread and never blocks farming.
Stdlib only, so it works inside the Android (Chaquopy) build.
"""

from __future__ import annotations

import base64
import hashlib
import json
import threading
import urllib.request

PROMPT = (
    "You are a Clash of Clans attack planner. Analyze this base screenshot. "
    "Reply with ONLY JSON: {\"townHall\": int, \"baseType\": str, "
    "\"weaknesses\": [str], \"recommendedArmy\": str, \"spells\": str, "
    "\"strategies\": [{\"name\": str, \"plan\": str, \"pros\": str, \"cons\": str}], "
    "\"threeStarProbability\": int 0-100, \"funnelPlan\": str, "
    "\"deployment\": [str], \"limitations\": str}. "
    "Give 2-3 strategies. Probability is an estimate; hidden traps/Teslas "
    "cannot be seen, say so in limitations."
)

_cache: dict[str, dict] = {}
_lock = threading.Lock()


def analyze(image_bytes: bytes, api_key: str, model: str = "gemini-2.0-flash",
            timeout: float = 45.0) -> dict:
    """Analyze a base screenshot (PNG/JPEG bytes). Cached by image hash."""
    if not api_key:
        return {"error": "AI advisor disabled: no Gemini API key configured."}
    key = hashlib.sha256(image_bytes).hexdigest()
    with _lock:
        if key in _cache:
            return {**_cache[key], "cached": True}
    mime = "image/png" if image_bytes[:8] == b"\x89PNG\r\n\x1a\n" else "image/jpeg"
    body = json.dumps({"contents": [{"parts": [
        {"text": PROMPT},
        {"inline_data": {"mime_type": mime,
                         "data": base64.b64encode(image_bytes).decode()}},
    ]}]}).encode()
    url = (f"https://generativelanguage.googleapis.com/v1beta/models/"
           f"{model}:generateContent")
    req = urllib.request.Request(
        url, data=body, method="POST",
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.load(resp)
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        start, end = text.find("{"), text.rfind("}")
        result = json.loads(text[start:end + 1])
    except Exception as exc:  # network, quota, bad JSON: never crash the bot
        return {"error": f"AI advisor failed: {exc}"}
    with _lock:
        if len(_cache) >= 64:
            _cache.clear()
        _cache[key] = result
    return result


def analyze_async(image_bytes: bytes, api_key: str, callback,
                  model: str = "gemini-2.0-flash") -> threading.Thread:
    """Run analyze() on a daemon thread; callback(result) when done."""
    def run() -> None:
        callback(analyze(image_bytes, api_key, model))
    thread = threading.Thread(target=run, daemon=True, name="ai-advisor")
    thread.start()
    return thread
