"""Optional root boost (off by default, [root] enabled = true).

Uses root only for performance/reliability on the user's own phone:
- whitelist the game + this app from Doze/battery optimisation
- raise the game process priority (renice)
No hiding, no anti-detection, no game modification.
"""

from __future__ import annotations

import subprocess

PACKAGES = ("com.supercell.clashofclans", "com.cocfarm.app")


def _su(command: str, timeout: float = 10.0) -> bool:
    try:
        return subprocess.run(["su", "-c", command], timeout=timeout,
                              capture_output=True).returncode == 0
    except Exception:
        return False


def available() -> bool:
    return _su("id -u | grep -qx 0", timeout=5.0)


def boost() -> dict:
    """Apply the boost; returns what actually succeeded."""
    if not available():
        return {"root": False}
    done = {"root": True}
    for pkg in PACKAGES:
        done[f"whitelist:{pkg}"] = _su(f"dumpsys deviceidle whitelist +{pkg}")
        done[f"appops:{pkg}"] = _su(
            f"cmd appops set {pkg} RUN_ANY_IN_BACKGROUND allow")
    done["renice"] = _su(
        "pid=$(pidof com.supercell.clashofclans); "
        "[ -n \"$pid\" ] && renice -n -5 -p $pid")
    return done
