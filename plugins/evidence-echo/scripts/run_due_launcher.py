"""Stable launcher the OS task starts: <data>/scheduling/run-due.py is a copy of this file.

It never points at the plugin cache path (that changes on every plugin update). It reads
runtime.json next to it (written by the SessionStart hook on every session start), sets the
data folder and the plugin data folder, and runs `ev.py run-due` from the current plugin root.
If that root is gone it logs one line and exits 0: the next Claude Code session refreshes it.
Stdlib only.
"""
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE.parent


def _log_failure(message):
    try:
        row = {"topic": None, "kind": "scheduler", "trigger": "scheduled", "slot": None,
               "started": datetime.now(timezone.utc).isoformat(),
               "finished": datetime.now(timezone.utc).isoformat(),
               "outcome": "failed", "error": message}
        with open(HERE / "runs.jsonl", "a", encoding="utf-8") as fh:
            fh.write(json.dumps(row) + "\n")
    except OSError:
        pass


def main():
    try:
        runtime = json.loads((HERE / "runtime.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        runtime = {}
    root = runtime.get("plugin_root") or ""
    ev = Path(root) / "scripts" / "ev.py" if root else None
    if ev is None or not ev.is_file():
        _log_failure("plugin folder moved — open Claude Code once to refresh")
        return 0
    env = dict(os.environ)
    env["EV_ECHO_DATA_DIR"] = str(DATA_DIR)
    if runtime.get("plugin_data"):
        env["EV_ECHO_PLUGIN_DATA"] = runtime["plugin_data"]
    # The engine's output goes to launcher.log (the last wake only): under pythonw the inherited
    # stdout/stderr are invalid handles, and the first write to them killed the engine unseen.
    log_path = HERE / "launcher.log"
    try:
        log = open(log_path, "w", encoding="utf-8")
    except OSError:
        log = None
    try:
        code = subprocess.run([sys.executable, str(ev), "run-due"], env=env, check=False,
                              stdin=subprocess.DEVNULL, stdout=log or subprocess.DEVNULL,
                              stderr=subprocess.STDOUT,
                              creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).returncode
    except OSError as exc:
        _log_failure(f"could not start the engine: {exc}")
        return 0
    finally:
        if log:
            log.close()
    if code != 0:
        _log_failure(f"the engine stopped with exit code {code}: {_last_line(log_path)}")
    return 0


def _last_line(path):
    """The engine's last words (the build's failure line, a traceback's last line), kept short."""
    try:
        lines = [l.strip() for l in path.read_text(encoding="utf-8", errors="replace").splitlines() if l.strip()]
    except (OSError, AttributeError):
        return "no output"
    for line in reversed(lines):
        if line.startswith("Evidence Echo setup failed") or line.startswith("Evidence Echo needs"):
            return line[:300]
    return (lines[-1][:300] if lines else "no output") + f" (see {path.name})"


if __name__ == "__main__":
    sys.exit(main())
