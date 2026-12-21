#!/usr/bin/env python3
"""Active-demo state + Claude Code hooks for custom-storyblok-demo.

Why this exists (2026-12-21): every custom-demo rule was prose. Prose gets
skimmed, dropped by context summaries, and the gate only ran when Darwin
remembered. This script holds the demo's state outside the conversation and
feeds it back at the moments rules get lost.

State lives outside any repo (machine-local, may name the account):
    ~/.config/darwin/active-demo.json
    ~/.config/darwin/demos/<account>/last-gate.txt

Operator / Darwin commands:
    demo_state.py start --account x --space 1 --site https://... --prefix x- \
        [--repo /abs/path] [--modules strata,figma] [--gate-arg=--commerce ...]
    demo_state.py phase intake|standup|build|closeout|handover|done
    demo_state.py gate            # run demo-gate.py now, store the result
    demo_state.py show
    demo_state.py stop            # no active demo; hooks go quiet
    demo_state.py install-repo    # hooks + agents + AGENTS.md block in the demo repo

Hook entry points (wired in .claude/settings.json):
    hook-prompt   UserPromptSubmit: phase, file to read, open gate FAILs
    hook-session  SessionStart (startup|resume|compact): non-negotiables,
                  checklist, open FAILs, re-read instruction
    hook-stop     Stop: refresh the gate in the background during build;
                  in phase handover, block the stop while the gate FAILs
"""
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys

HOME = pathlib.Path.home()
CFG = HOME / ".config" / "darwin"
STATE = CFG / "active-demo.json"
DARWIN = pathlib.Path(__file__).resolve().parents[2]
SKILL = DARWIN / ".claude" / "skills" / "custom-storyblok-demo"
GATE = SKILL / "demo-gate.py"
PHASES = ["intake", "standup", "build", "closeout", "handover", "done"]
PHASE_FILES = {
    "intake": ["phases/1-intake.md", "recipes.md"],
    "standup": ["phases/2-standup.md", "reference/storyblok-api.md"],
    "build": ["phases/3-parallel-build.md", "rules/blocks-and-design.md",
              "rules/language.md", "rules/standard-pieces.md"],
    "closeout": ["phases/4-close-out.md"],
    "handover": ["phases/4-close-out.md"],
    "done": [],
}
GATE_MAX_AGE_MIN = 20


def now():
    return dt.datetime.now().astimezone()


def load():
    if not STATE.exists():
        return None
    try:
        s = json.loads(STATE.read_text())
    except Exception:
        return None
    return s if s.get("active") else None


def save(s):
    CFG.mkdir(parents=True, exist_ok=True)
    s["updated"] = now().isoformat(timespec="seconds")
    STATE.write_text(json.dumps(s, indent=2))


def demo_dir(s):
    d = CFG / "demos" / s["account"]
    d.mkdir(parents=True, exist_ok=True)
    return d


def gate_cmd(s):
    return ["python3", str(GATE), "--space", str(s["space"]), "--site", s["site"],
            "--prefix", s["prefix"], *s.get("gate_args", [])]


def run_gate(s, timeout=240):
    out = demo_dir(s) / "last-gate.txt"
    try:
        r = subprocess.run(gate_cmd(s), capture_output=True, text=True, timeout=timeout)
        body = r.stdout + (("\n" + r.stderr) if r.returncode not in (0, 1) else "")
    except subprocess.TimeoutExpired:
        body = "GATE TIMEOUT\n"
    out.write_text(f"# {now().isoformat(timespec='seconds')}\n{body}")
    return body


def run_gate_background(s):
    d = demo_dir(s)
    lock = d / "gate.running"
    if lock.exists() and (now().timestamp() - lock.stat().st_mtime) < 600:
        return
    lock.touch()
    script = (f"import subprocess,sys; sys.path.insert(0,{str(pathlib.Path(__file__).parent)!r});"
              f"import demo_state as d; s=d.load();"
              f"s and d.run_gate(s);"
              f"import pathlib; pathlib.Path({str(lock)!r}).unlink(missing_ok=True)")
    subprocess.Popen(["python3", "-c", script], stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, start_new_session=True)


def last_gate(s):
    f = demo_dir(s) / "last-gate.txt"
    if not f.exists():
        return None, [], []
    lines = f.read_text().splitlines()
    stamp = lines[0][2:] if lines and lines[0].startswith("# ") else "?"
    fails = [l for l in lines if l.startswith("FAIL") or "TIMEOUT" in l or "Traceback" in l]
    checks = [l for l in lines if l.startswith("CHECK")]
    return stamp, fails, checks


def gate_age_min(s):
    f = demo_dir(s) / "last-gate.txt"
    if not f.exists():
        return None
    return (now().timestamp() - f.stat().st_mtime) / 60


def summary(s, full=False):
    stamp, fails, checks = last_gate(s)
    files = ", ".join(f".claude/skills/custom-storyblok-demo/{p}" for p in PHASE_FILES[s["phase"]])
    out = [
        f"ACTIVE CUSTOM DEMO: {s['account']} — phase {s['phase'].upper()} "
        f"(space {s['space']}, site {s['site']}, modules: {', '.join(s.get('modules', [])) or 'none ticked'}).",
        "Skill custom-storyblok-demo is in force: invoke it via the Skill tool if this session has not. "
        "(If this prompt is about something else, ignore this note.)",
    ]
    if files:
        out.append(f"Phase files (read in full before acting in this phase): {files}.")
    out.append("The task plan = checklist.md 'Always built' + ticked modules. A line leaves only "
               "when the operator removes it in chat. A deadline changes order, never scope.")
    if stamp is None:
        out.append("Gate: never run for this demo. Run `python3 .claude/hooks/demo_state.py gate`.")
    elif fails:
        shown = fails if full else fails[:12]
        out.append(f"Gate {stamp}: {len(fails)} FAIL (= the remaining plan):")
        out += [f"  {l}" for l in shown]
        if len(fails) > len(shown):
            out.append(f"  … {len(fails) - len(shown)} more in ~/.config/darwin/demos/{s['account']}/last-gate.txt")
    else:
        out.append(f"Gate {stamp}: 0 FAIL. {len(checks)} CHECK lines still need a hand check.")
    if s["phase"] in ("closeout", "handover"):
        out.append("Hand-over needs: gate 0 FAIL, every CHECK done by hand, the demo-verifier "
                   "agent's report (built nothing, checks the real surfaces), gate output pasted.")
    return "\n".join(out)


def emit(event, text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}))


# ---------- hooks ----------

def hook_prompt():
    s = load()
    if not s or s["phase"] == "done":
        return
    emit("UserPromptSubmit", summary(s))


def hook_session():
    s = load()
    if not s or s["phase"] == "done":
        return
    try:
        src = json.loads(sys.stdin.read() or "{}").get("source", "")
    except Exception:
        src = ""
    parts = [summary(s, full=True)]
    if src == "compact":
        parts.insert(0, "CONTEXT WAS JUST SUMMARISED. Summaries keep the plan but drop the rules: "
                        "re-read SKILL.md, checklist.md and the phase files below before the next action.")
    skill = SKILL / "SKILL.md"
    check = SKILL / "checklist.md"
    if skill.exists():
        parts.append("---- custom-storyblok-demo/SKILL.md ----\n" + skill.read_text())
    if check.exists():
        parts.append("---- custom-storyblok-demo/checklist.md ----\n" + check.read_text())
    emit("SessionStart", "\n\n".join(parts))


def hook_stop():
    s = load()
    if not s or s["phase"] not in ("build", "closeout", "handover"):
        return
    try:
        ev = json.loads(sys.stdin.read() or "{}")
    except Exception:
        ev = {}
    if s["phase"] == "handover":
        if ev.get("stop_hook_active"):
            return  # already blocked once this turn: let the turn end, never loop
        age = gate_age_min(s)
        if age is None or age > 5:
            run_gate(s, timeout=110)
        stamp, fails, _ = last_gate(s)
        if fails:
            reason = ("Hand-over blocked by the demo gate (" + stamp + "): " + str(len(fails)) +
                      " FAIL.\n" + "\n".join(fails[:20]) +
                      "\nBuild these, or ask the operator to remove the line in chat. If you are "
                      "only answering a question mid-hand-over, say that the gate still fails and stop.")
            print(json.dumps({"decision": "block", "reason": reason}))
        return
    age = gate_age_min(s)
    if age is None or age > GATE_MAX_AGE_MIN:
        run_gate_background(s)


# ---------- commands ----------

def install_repo(s):
    repo = pathlib.Path(s.get("repo") or "")
    if not repo.is_dir():
        sys.exit("No repo in state (start --repo /abs/path) or path missing")
    hook = f"python3 {pathlib.Path(__file__).resolve()}"
    settings = repo / ".claude" / "settings.local.json"
    settings.parent.mkdir(exist_ok=True)
    cur = json.loads(settings.read_text()) if settings.exists() else {}
    cur["hooks"] = {
        "UserPromptSubmit": [{"hooks": [{"type": "command", "command": f"{hook} hook-prompt"}]}],
        "SessionStart": [{"matcher": "startup|resume|compact",
                          "hooks": [{"type": "command", "command": f"{hook} hook-session"}]}],
        "Stop": [{"hooks": [{"type": "command", "command": f"{hook} hook-stop", "timeout": 120}]}],
    }
    settings.write_text(json.dumps(cur, indent=2))
    agents = repo / ".claude" / "agents"
    agents.mkdir(exist_ok=True)
    for a in (DARWIN / ".claude" / "agents").glob("demo-*.md"):
        link = agents / a.name
        if link.is_symlink() or link.exists():
            link.unlink()
        link.symlink_to(a)
    gi = repo / ".gitignore"
    lines = gi.read_text().splitlines() if gi.exists() else []
    for p in (".claude/settings.local.json", ".claude/agents/demo-*.md"):
        if p not in lines:
            lines.append(p)
    gi.write_text("\n".join(lines) + "\n")
    # Cursor and other tools read AGENTS.md; they get no Claude hooks.
    begin, end = "<!-- darwin:demo-rules -->", "<!-- /darwin:demo-rules -->"
    block = f"""{begin}
## Demo rules (managed by Darwin; edit the Darwin skill, not this block)

Any agent working in this repo (Claude Code, Cursor, Cowork) follows these.

- The build plan is Darwin's `custom-storyblok-demo/checklist.md` "Always built"
  list plus the ticked modules ({', '.join(s.get('modules', [])) or 'none'}).
  Nothing on it is optional unless the operator removes it in chat.
- Before saying a piece is done, run the gate and read its FAIL lines:

      {' '.join(gate_cmd(s))}

- Verify on the surface the operator uses: deployed site with a cache-buster,
  the Visual Editor, published content. A 200 or a re-fetch is not proof.
- Every block: named Layout first in General, presets with their own element
  screenshot and none default, rich text for body copy, blank add renders,
  mobile-first at 375 / 768 / 1024 / 1440.
- Commit only your own paths (never `git add -A`), then deploy and verify.
{end}"""
    ag = repo / "AGENTS.md"
    txt = ag.read_text() if ag.exists() else "# AGENTS.md\n"
    if begin in txt:
        txt = txt.split(begin)[0] + block + txt.split(end, 1)[1]
    else:
        txt = txt.rstrip() + "\n\n" + block + "\n"
    ag.write_text(txt)
    print(f"Installed hooks, demo agents and the AGENTS.md block in {repo}")


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd = a[0]
    if cmd == "hook-prompt":
        return hook_prompt()
    if cmd == "hook-session":
        return hook_session()
    if cmd == "hook-stop":
        return hook_stop()
    if cmd == "start":
        import argparse
        p = argparse.ArgumentParser()
        p.add_argument("--account", required=True)
        p.add_argument("--space", required=True, type=int)
        p.add_argument("--site", required=True)
        p.add_argument("--prefix", required=True)
        p.add_argument("--repo", default="")
        p.add_argument("--modules", default="")
        p.add_argument("--phase", default="intake", choices=PHASES)
        p.add_argument("--gate-arg", action="append", default=[],
                       help="extra demo-gate.py argument, e.g. --gate-arg=--commerce")
        o = p.parse_args(a[1:])
        gate_args = o.gate_arg  # passed through as-is: --template-folder=x works
        save({"active": True, "account": o.account, "space": o.space, "site": o.site,
              "prefix": o.prefix, "repo": o.repo, "phase": o.phase,
              "modules": [m for m in o.modules.split(",") if m], "gate_args": gate_args,
              "started": now().isoformat(timespec="seconds")})
        print(summary(load()))
        return
    s = load()
    if not s:
        sys.exit("No active demo. Start one: demo_state.py start --account … --space … --site … --prefix …")
    if cmd == "phase":
        if len(a) < 2 or a[1] not in PHASES:
            sys.exit(f"phase one of {PHASES}")
        s["phase"] = a[1]
        save(s)
        print(summary(s))
    elif cmd == "gate":
        print(run_gate(s))
    elif cmd == "show":
        print(json.dumps(s, indent=2))
        print(summary(s, full=True))
    elif cmd == "stop":
        s["active"] = False
        save(s)
        print(f"Demo {s['account']} no longer active.")
    elif cmd == "install-repo":
        install_repo(s)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
