"""harness2 helper: library, snapshots, candidates, blind probes, ledger and lessons.

Method from google-research/harness2 (Apache-2.0). Stdlib only.
Library lives at ~/.claude/harness2 (override with HARNESS2_HOME).
"""

from __future__ import annotations

import argparse
import datetime as dt
import difflib
import filecmp
import glob
import json
import os
import random
import shutil
import string
import sys
from pathlib import Path

HOME = Path(os.environ.get("HARNESS2_HOME", Path.home() / ".claude" / "harness2"))
CLAUDE = Path.home() / ".claude"
MAX_BYTES = 1_000_000
VERDICTS = ("helped", "hurt", "no-effect", "confounded")

DEFAULT_CONFIG = {
    "roots": {
        "ws": "E:/Claude-Editor",
        "userskills": str(CLAUDE / "skills"),
        "memory": str(CLAUDE / "projects" / "E--Claude-Editor" / "memory"),
    },
    "include": {
        "ws": [
            "CLAUDE.md",
            ".claude/skills/**/*.md",
            ".claude/agents/**/*.md",
            ".claude/settings.json",
            ".claude/settings.local.json",
            "tools/*.py",
            "brand/brand.json",
        ],
        "userskills": [
            "my-style/**/*",
            "talking-head-editor/**/*",
            "raw-cut/**/*",
            "telugu-captions/**/*",
            "resolve-handoff/**/*",
            "harness2/**/*",
        ],
        "memory": ["*.md"],
    },
}


def today() -> str:
    return dt.date.today().isoformat()


def config() -> dict:
    p = HOME / "harness.json"
    if not p.exists():
        sys.exit("library not initialised: run `h2.py init` first")
    return json.loads(p.read_text(encoding="utf-8"))


def run_dir(slug: str) -> Path:
    d = HOME / "runs" / slug
    if not d.exists():
        sys.exit(f"no run {slug!r} under {HOME / 'runs'}")
    return d


def live_files(cfg: dict) -> dict[str, Path]:
    """key 'root/rel/path' -> live absolute path, for every file the config names."""
    out: dict[str, Path] = {}
    for root, base in cfg["roots"].items():
        base_p = Path(base).expanduser()
        for pat in cfg["include"].get(root, []):
            for f in glob.glob(str(base_p / pat), recursive=True):
                fp = Path(f)
                if fp.is_file() and fp.stat().st_size <= MAX_BYTES and "__pycache__" not in fp.parts:
                    out[f"{root}/{fp.relative_to(base_p).as_posix()}"] = fp
    return out


def key_to_live(cfg: dict, key: str) -> Path:
    root, rel = key.split("/", 1)
    return Path(cfg["roots"][root]).expanduser() / rel


def tree(d: Path) -> dict[str, Path]:
    return {p.relative_to(d).as_posix(): p for p in d.rglob("*") if p.is_file()}


# ---------------------------------------------------------------- commands


def cmd_init(a):
    (HOME / "runs").mkdir(parents=True, exist_ok=True)
    cfg = HOME / "harness.json"
    if not cfg.exists():
        cfg.write_text(json.dumps(DEFAULT_CONFIG, indent=2), encoding="utf-8")
    for name, head in {
        "ledger.md": "# Edit ledger\n\nOne row per harness component changed in a Train run.\n",
        "lessons.md": "# Lessons\n\nAt most one transferable lesson per Train run. Read before every new video.\n",
    }.items():
        if not (HOME / name).exists():
            (HOME / name).write_text(head, encoding="utf-8")
    cmd_index(a)
    print(f"library ready at {HOME}")


def cmd_snapshot(a):
    cfg = config()
    d = HOME / "runs" / a.run
    base = d / "base"
    if base.exists():
        sys.exit(f"{base} exists; pick a new run slug")
    files = live_files(cfg)
    for key, src in files.items():
        dst = base / key
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    (d / "notes.md").write_text(f"# {a.run}\n\ndate: {today()}\ntask: {a.task or ''}\n\n## Evidence\n\n## Decisions\n", encoding="utf-8")
    print(f"snapshot: {len(files)} files -> {base}")


def cmd_candidate(a):
    d = run_dir(a.run)
    src = d / (a.source or "base")
    dst = d / a.name
    if dst.exists():
        sys.exit(f"{dst} exists")
    shutil.copytree(src, dst)
    print(f"candidate {a.name}: edit files under {dst}")


def cmd_diff(a):
    d = run_dir(a.run)
    left, right = tree(d / (a.against or "base")), tree(d / a.name)
    changed = 0
    for key in sorted(set(left) | set(right)):
        l, r = left.get(key), right.get(key)
        if l and r and filecmp.cmp(l, r, shallow=False):
            continue
        changed += 1
        if not l:
            print(f"+++ ADDED {key}")
            continue
        if not r:
            print(f"--- DELETED {key}")
            continue
        lt = l.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
        rt = r.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
        sys.stdout.writelines(difflib.unified_diff(lt, rt, f"a/{key}", f"b/{key}"))
    print(f"\n{changed} file(s) differ" if changed else "no difference (KEEP_BASE)")


def cmd_apply(a):
    cfg = config()
    d = run_dir(a.run)
    base, cand = tree(d / "base"), tree(d / a.name)
    backup = d / f"backup-{dt.datetime.now():%Y%m%d-%H%M%S}"
    todo = []
    for key in sorted(set(base) | set(cand)):
        b, c = base.get(key), cand.get(key)
        if b and c and filecmp.cmp(b, c, shallow=False):
            continue
        live = key_to_live(cfg, key)
        # refuse if the live file moved on since the snapshot (someone else edited it)
        if b and live.exists() and not filecmp.cmp(b, live, shallow=False) and not a.force:
            sys.exit(f"live file changed since snapshot: {live}\nre-snapshot or pass --force")
        todo.append((key, c, live))
    if not todo:
        print("nothing to apply (KEEP_BASE)")
        return
    for key, c, live in todo:
        if live.exists():
            bk = backup / key
            bk.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(live, bk)
        if c is None:
            if a.allow_delete:
                live.unlink(missing_ok=True)
                print(f"deleted  {live}")
            else:
                print(f"skipped delete (pass --allow-delete): {live}")
            continue
        live.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(c, live)
        print(f"applied  {live}")
    print(f"backup of previous versions: {backup}")


def cmd_shuffle(a):
    d = run_dir(a.run)
    pairs = [x.split("=", 1) for x in a.items]
    if any(len(p) != 2 for p in pairs):
        sys.exit("items look like NAME=path/to/probe.mp4")
    letters = list(string.ascii_uppercase[: len(pairs)])
    random.shuffle(letters)
    out = d / "probes"
    out.mkdir(exist_ok=True)
    key = {}
    for (name, path), letter in zip(pairs, letters):
        src = Path(path)
        dst = out / f"{letter}{src.suffix}"
        shutil.copy2(src, dst)
        key[letter] = {"candidate": name, "source": str(src)}
    (d / "probe-key.json").write_text(json.dumps(key, indent=2), encoding="utf-8")
    for letter in sorted(key):
        print(out / f"{letter}{Path(key[letter]['source']).suffix}")
    print("key saved; run `h2.py reveal` only after the pick")


def cmd_reveal(a):
    key = json.loads((run_dir(a.run) / "probe-key.json").read_text(encoding="utf-8"))
    for letter in sorted(key):
        print(f"{letter} = {key[letter]['candidate']}")


def cmd_log_edit(a):
    if a.verdict not in VERDICTS:
        sys.exit(f"verdict must be one of {VERDICTS}")
    row = (
        f"\n## {today()} · {a.run} · {a.component}\n"
        f"- candidates: {a.candidates}\n- change: {a.change}\n"
        f"- observed: {a.observed}\n- verdict: **{a.verdict}**\n"
    )
    with open(HOME / "ledger.md", "a", encoding="utf-8") as f:
        f.write(row)
    print("ledger row added")


def cmd_log_lesson(a):
    if a.none:
        body = f"\n## {today()} · {a.run}\nNO_ENTRY\n"
    else:
        if not all([a.cue, a.lesson, a.evidence, a.confidence]):
            sys.exit("need --cue --lesson --evidence --confidence (or --none)")
        body = (
            f"\n## {today()} · {a.run}\n- cue: {a.cue}\n- lesson: {a.lesson}\n"
            f"- evidence: {a.evidence}\n- confidence: {a.confidence}\n"
        )
    with open(HOME / "lessons.md", "a", encoding="utf-8") as f:
        f.write(body)
    print("lesson recorded")


def cmd_lessons(a):
    text = (HOME / "lessons.md").read_text(encoding="utf-8")
    blocks = [b for b in text.split("\n## ")[1:] if "NO_ENTRY" not in b]
    words = [w.lower() for w in (a.grep or "").split()]
    hits = [b for b in blocks if not words or any(w in b.lower() for w in words)]
    for b in hits:
        print("## " + b.strip() + "\n")
    print(f"{len(hits)} of {len(blocks)} lesson(s)")


def cmd_index(a):
    runs = sorted((HOME / "runs").iterdir()) if (HOME / "runs").exists() else []
    lines = ["# harness2 library", "", f"updated {today()}", "",
             "- `lessons.md`: transferable lessons (read first)",
             "- `ledger.md`: what each edit did", "- `harness.json`: what counts as the harness", "",
             "| run | task | candidates | final |", "| --- | --- | --- | --- |"]
    for r in runs:
        if not r.is_dir():
            continue
        task = ""
        n = r / "notes.md"
        if n.exists():
            for line in n.read_text(encoding="utf-8").splitlines():
                if line.startswith("task:"):
                    task = line[5:].strip()
        cands = [c.name for c in r.iterdir() if c.is_dir() and c.name not in ("base", "probes") and not c.name.startswith("backup-")]
        lines.append(f"| {r.name} | {task} | {', '.join(sorted(cands))} | {'yes' if (r / 'FINAL').exists() else '-'} |")
    (HOME / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"index: {len(runs)} run(s)")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("init", help="create the library and default harness.json")
    x = s.add_parser("snapshot", help="copy the live harness into runs/<run>/base")
    x.add_argument("--run", required=True); x.add_argument("--task", help="one line: what the task was")
    x = s.add_parser("candidate", help="copy base (or --source) into runs/<run>/<name> to edit")
    x.add_argument("--run", required=True); x.add_argument("--name", required=True); x.add_argument("--source")
    x = s.add_parser("diff", help="unified diff of a candidate against base (or --against)")
    x.add_argument("--run", required=True); x.add_argument("--name", required=True); x.add_argument("--against")
    x = s.add_parser("apply", help="write a candidate onto the live files (backs up first)")
    x.add_argument("--run", required=True); x.add_argument("--name", required=True)
    x.add_argument("--force", action="store_true", help="apply even if live files changed since snapshot")
    x.add_argument("--allow-delete", action="store_true")
    x = s.add_parser("shuffle", help="copy probes to blind letters: NAME=path ...")
    x.add_argument("--run", required=True); x.add_argument("items", nargs="+")
    x = s.add_parser("reveal", help="show which letter was which candidate")
    x.add_argument("--run", required=True)
    x = s.add_parser("log-edit", help="append an edit row to ledger.md")
    for f in ("run", "component", "candidates", "change", "observed", "verdict"):
        x.add_argument(f"--{f}", required=True)
    x = s.add_parser("log-lesson", help="append one lesson (or --none) to lessons.md")
    x.add_argument("--run", required=True)
    for f in ("cue", "lesson", "evidence", "confidence"):
        x.add_argument(f"--{f}")
    x.add_argument("--none", action="store_true")
    x = s.add_parser("lessons", help="print lessons, optionally filtered by words")
    x.add_argument("--grep")
    s.add_parser("index", help="rebuild INDEX.md")
    a = p.parse_args()
    {"init": cmd_init, "snapshot": cmd_snapshot, "candidate": cmd_candidate, "diff": cmd_diff,
     "apply": cmd_apply, "shuffle": cmd_shuffle, "reveal": cmd_reveal, "log-edit": cmd_log_edit,
     "log-lesson": cmd_log_lesson, "lessons": cmd_lessons, "index": cmd_index}[a.cmd](a)


if __name__ == "__main__":
    main()
