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

- Fast human profile (defaults): troop/wave speed max, builder troop
  speed 8, shorter base/result looks, shorter tap holds, fewer
  hesitations, screen polling 0.5s -> 0.2s, loop delay 3s -> 1s.
  Still randomised/human-like, just at a fast player's pace.
- Immediate economy: collect every round (was every 7), walls on by
  default keeping only 30% reserve (was off, 70%).
- Optional root boost: farmbot/rootboost.py (Doze whitelist, game
  process priority). Off by default, no hiding/game modification.

- Notification/volume fix: System UI overlays (volume panel, heads-up
  notifications) no longer count as "another app in front", and
  screenshots wait briefly for the panel to clear instead of failing
  template matches / quitting the round.
- Troop speed default 8 (0.03s tap pause at 9 dropped taps).
- Smart deploy: sides ranked weakest-first by edge density just inside
  each deploy line; army starts from the weakest approach.
- AI advisor + root boost now in Settings UI (ai.enabled/api_key/model,
  root.enabled) via AiConfig/RootConfig + form fields.
- Fast profile enforced on settings load (old files kept slow values).
- AI advisor wired into attacks (async log) + Test AI advisor button
  in Settings > AI Smart analyzing the last scouted base.
- Bot speed choice in Settings > AI Smart: Slow/Normal/Fast/Turbo.
