"""Append a verifiable entry to docs/AGENT_LOG.md.

The tool runs the check command itself, so the exit code and output in the log are real.
python tools/log_step.py --task T1 --did "what changed" --why "reason" --check "python -m unittest"
"""
import argparse
import subprocess
from datetime import datetime
from pathlib import Path


def sh(cmd):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, errors="replace")
    return p.returncode, (p.stdout + p.stderr).strip()


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--task", required=True)
    a.add_argument("--did", required=True)
    a.add_argument("--why", default="")
    a.add_argument("--check", help="command that proves the step works")
    args = a.parse_args()
    entry = [f"\n## {datetime.now():%Y-%m-%d %H:%M} | {args.task}", f"- Did: {args.did}"]
    if args.why:
        entry.append(f"- Why: {args.why}")
    code, changed = sh("git status --short")
    if code == 0 and changed:
        entry.append("- Files changed:\n```\n" + changed + "\n```")
    result = 0
    if args.check:
        result, output = sh(args.check)
        tail = "\n".join(output.splitlines()[-15:])
        entry.append(f"- Check: `{args.check}` -> **{'PASS' if result == 0 else 'FAIL'}** "
                     f"(exit {result})\n```\n{tail}\n```")
    else:
        entry.append("- Check: none (unverified)")
    log = Path("docs/AGENT_LOG.md")
    with log.open("a", encoding="utf-8") as f:
        f.write("\n".join(entry) + "\n")
    print("logged", args.task)
    raise SystemExit(result)


if __name__ == "__main__":
    main()
