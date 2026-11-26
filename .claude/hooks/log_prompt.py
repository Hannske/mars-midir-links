"""Claude Code hook: append every prompt, verbatim, to log/prompts.md.

Runs on each UserPromptSubmit event. It prints nothing (anything printed
would be added to Claude's context), records no file paths (keeping your
username out of the public log) and never blocks a prompt.
"""
import datetime
import json
import pathlib
import sys


def main():
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8", errors="replace") or "{}")
        prompt = data.get("prompt", "")
        if not prompt:
            return
        log = pathlib.Path(__file__).resolve().parents[2] / "log" / "prompts.md"
        stamp = datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M (UTC%z)")
        session = str(data.get("session_id", ""))[:8]
        quoted = "\n".join("> " + line if line.strip() else ">" for line in prompt.splitlines())
        with log.open("a", encoding="utf-8") as f:
            f.write(f"\n**{stamp}** · Claude Code · session `{session}`\n\n{quoted}\n")
    except Exception:
        pass  # logging must never stop the session


if __name__ == "__main__":
    main()
