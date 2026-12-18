# Changes in this upgraded build

Based on COCFARM for Android by BilinP (GPL-3.0, see LICENSE).
All original features preserved.

- Performance: resized-template cache in farmbot/vision.py — repeated
  template searches no longer re-resize the same template every time.
- AI advisor (optional, off by default): farmbot/ai_advisor.py adds
  base analysis (weaknesses, army, 2-3 strategies, 3-star estimate)
  via a user-supplied free Gemini API key. Runs on a background
  thread, cached by screenshot hash, never blocks farming, and
  fails gracefully without a key or network.
- Config: documented [ai] section in farmbot.example.toml.
