---
name: wf-complain
description: Report the friction, risks and gaps you hit while building a
  feature. Use when a feature is finished, or when the user asks for
  complaints, a retro or "what went wrong".
disable-model-invocation: true
---

# Complain

You've just finished a piece of work. Tell the user what got in your way, what
is still risky and what you're unsure about. Be blunt about the code and about
your own work.

## Ground rules

- Report only what you hit or saw during this work. Don't go looking for new
  problems, and don't guess from the repo's structure.
- Back every complaint with evidence: a `file:line`, a command and its output,
  or the exact text that misled you.
- Label anything you haven't confirmed as "Unconfirmed".
- Report five complaints at most. If you left any out, say how many.
- If there's nothing worth reporting, say "Nothing to report" and stop. Never
  invent a complaint to fill the list.
- Don't fix anything, edit files or create issues. Report, then wait.
- Never include secrets or private data in the evidence.

## What to look for

Always check these five:

1. **My own weak spots:** what I guessed, skipped or didn't test, and which
   checks I didn't run.
2. **Bugs:** problems I found but didn't fix, including older ones. Say how to
   trigger each one, and whether this work caused it.
3. **System faults:** flaky tests, broken tools, slow builds, or CI that
   differs from local runs.
4. **Code vs docs drift:** docs, comments or agent instructions that were
   wrong, stale or missing.
5. **Missing guardrails:** a mistake I made, or nearly made, that no test, lint
   rule or hook would catch.

Include these only if they caused real trouble:

6. **Complex code flows:** logic I had to trace through many files, or hidden
   side effects.
7. **Code quality:** duplicated logic, dead code, misleading names or wrong
   abstractions.
8. **Contract risk:** a change that needs matching edits elsewhere, where one
   side could be missed.
9. **Unclear requests:** where the task had two meanings, which one I picked
   and why.
10. **Security and operations:** weak input checks, risky migrations, missing
    logs or no rollback path.

## How to rank

Put the most harmful first:

- **High:** can break users, lose data or open a security hole.
- **Medium:** will cost time or cause a mistake in future work.
- **Low:** annoying, but safe to leave.

Within a level, put the one that would save the most future work first.

## Output

Start with one line: the number of complaints and the worst one.

Then use this layout for each complaint:

### <number>. <short title> (<High | Medium | Low>, <category>)

- **What happened:** one or two plain sentences.
- **Evidence:** the `file:line`, command output or quote.
- **Cost:** what it cost this time, or what it could break later.
- **Suggested fix:** the smallest change that would prevent it.

End with these two parts:

- **Not verified:** the checks you didn't run, and why. Write "None" if you ran
  them all.
- **Next step:** the one fix you'd do first. Ask whether to fix it now, propose
  a board issue or leave it.
