#!/usr/bin/python3
"""Pick words to practice from the spelling log, and save quiz scores.

    practice.py pick [--count 10]     write the due words to a file
    practice.py score WORD hit|miss   save one answer

Words sit in boxes 1 to 5. A hit moves a word up one box, so it comes back
later. A miss sends it back to box 1, so it comes back the next day.
"""
import argparse
import datetime
import fcntl
import json
import os
import tempfile
from pathlib import Path

CLAUDE_DIR = Path(os.environ.get("SPELLING_CLAUDE_DIR", Path.home() / ".claude"))
LOG_FILE = CLAUDE_DIR / "spelling-log.md"
SCORE_FILE = CLAUDE_DIR / "spelling-practice.json"
STATE_DIR = CLAUDE_DIR / "state"  # not tracked by git
DAYS_PER_BOX = {1: 1, 2: 3, 3: 7, 4: 21, 5: 60}


def load_words():
    """Group the gap and vocab rows by their correct word."""
    words = {}
    if not LOG_FILE.exists():
        return words
    for line in LOG_FILE.read_text().splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 4 or cells[3] not in ("gap", "vocab"):
            continue
        _, wrong, right, kind = cells
        word = words.setdefault(
            right.lower(), {"word": right, "kind": kind, "count": 0, "wrong": []}
        )
        if kind == "gap" and word["kind"] == "vocab":
            # A misspelling matters more, and must not be shown as a hint
            word.update(kind="gap", wrong=[])
        word["count"] += 1
        if kind != word["kind"]:
            continue
        if wrong not in word["wrong"]:
            word["wrong"].append(wrong)
    return words


def load_scores():
    return json.loads(SCORE_FILE.read_text()) if SCORE_FILE.exists() else {}


def warn_if_push_failed():
    result, stamp = STATE_DIR / "spelling-push.log", STATE_DIR / "spelling-push-date"
    today = datetime.date.today().isoformat()
    pushed = stamp.read_text().strip() if stamp.exists() else "never"
    if pushed != today and result.exists() and "failed on" in result.read_text():
        print(f"warning: the daily push is failing (last good: {pushed}), see {result}")


def pick(count):
    today = datetime.date.today().isoformat()
    scores = load_scores()
    due = [
        dict(word, box=scores.get(key, {}).get("box", 0))
        for key, word in load_words().items()
        if scores.get(key, {}).get("due", "") <= today
    ]
    # Most frequent first, then the least known
    due.sort(key=lambda word: (-word["count"], word["box"], word["word"].lower()))
    handle, path = tempfile.mkstemp(prefix="spell-practice-", suffix=".json")
    with os.fdopen(handle, "w") as output:
        json.dump(due[:count], output, indent=2, ensure_ascii=False)
    print(f"{len(due[:count])} of {len(due)} due words are in {path}")
    warn_if_push_failed()


def score(word, result):
    key = word.lower()
    if key not in load_words():
        raise SystemExit(f"not in the log: {word}")
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    with open(STATE_DIR / "spelling-practice.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)  # two quizzes may run at once
        save_score(key, result)


def save_score(key, result):
    scores = load_scores()
    entry = scores.setdefault(key, {"box": 0, "hits": 0, "misses": 0})
    if result == "hit":
        entry["box"] = min(entry["box"] + 1, 5)
        entry["hits"] += 1
    else:
        entry["box"] = 1
        entry["misses"] += 1
    due = datetime.date.today() + datetime.timedelta(days=DAYS_PER_BOX[entry["box"]])
    entry["due"] = due.isoformat()
    # Write a copy first, so a crash cannot leave half a file
    temporary = SCORE_FILE.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(scores, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    )
    temporary.replace(SCORE_FILE)
    print(f"saved: next practice on {entry['due']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    pick_parser = commands.add_parser("pick")
    pick_parser.add_argument("--count", type=int, default=10)
    score_parser = commands.add_parser("score")
    score_parser.add_argument("word")
    score_parser.add_argument("result", choices=("hit", "miss"))
    args = parser.parse_args()
    if args.command == "pick":
        pick(args.count)
    else:
        score(args.word, args.result)


if __name__ == "__main__":
    main()
