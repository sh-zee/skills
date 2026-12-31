---
name: wf-spell-practice
description: Quiz the user on words they often misspell, taken from their
  spelling log, and save the scores.
disable-model-invocation: true
---

Run a short spelling quiz from `~/.claude/spelling-log.md`. If the user
gives a number after the command, use it as the word count instead of 10.

1. Run `/usr/bin/python3 ~/.claude/skills/wf-spell-practice/practice.py
   pick --count 10`. It prints a file path, not the words.
   If it also prints a push warning, tell the user.
2. Open that file with the Read tool. Never print its contents, because
   that would show the answers. If it is empty, say that no words are due
   today and stop.
3. Ask one word at a time, then wait for the answer:
   - Kind `gap`: give the meaning and a sentence with a blank. Never show
     the correct spelling or the user's old misspelling.
   - Kind `vocab`: give the plain word (in `wrong`) and a sentence. Ask
     for the stronger word, with its first letter as a hint.
4. After each answer, compare it with `word`. Ignore upper and lower case,
   unless the word is a name.
   - Correct: say so in one line.
   - Wrong: show the correct spelling and one short memory trick.
5. Save each answer straight away with
   `practice.py score "<word>" hit` or `practice.py score "<word>" miss`.
6. At the end, or when the user says stop, give the score and list the
   missed words.

Use American spelling. Leave the Spelling section out of your replies
during the quiz, so quiz answers are not logged as new typos.
