---
name: wf-makify
description: Scan a project, ask clarifying questions, then create or update a Makefile with standard commands (lint, format, run, test, release, help). Use when the user types /wf-makify, or asks to add a Makefile or standardise a project's commands.
---

# Makify

Give the project one readable Makefile with the same command names as every
other project. Each target wraps the tools the project already uses.

Work in this order: scan, ask, write, verify, report. Don't write or change
any file until the user has answered your questions.

## Standard targets

Skip any target that doesn't apply to the project. Never add an empty or
fake target.

| Target | What it does |
| --- | --- |
| `help` | List every setting and command. The default target |
| `lint:check` | Report lint problems. Change no files |
| `lint:fix` | Fix the lint problems that can be fixed automatically |
| `format:check` | Report formatting problems. Change no files |
| `format:fix` | Format the code |
| `run:dev` | Run in development mode, with hot reload if supported |
| `run:prod` | Build, then run the production version locally |
| `test` | Run every test type that can run locally |
| `test:<type>` | Run one test type that exists, such as `test:unit` |
| `release` | Check, version, tag and publish a release |

## 1. Scan the project

Read before you ask. Look at:

- manifests, lockfiles and pinned tool versions
- linter, formatter and test configs
- test folders and test types
- CI workflows, and the exact commands they run
- existing Makefiles, package scripts and shell scripts
- `.env.example`, ports, containers and databases
- code generation, migrations and build steps
- version files, tags, changelogs and release scripts
- agent and contributor docs, such as `AGENTS.md` and `CONTRIBUTING.md`

Then show a short summary:

- the stack and tools you found
- each target you plan to add, and the command it will run
- each target you plan to skip, and why
- anything missing, unclear or contradictory

## 2. Ask until it is clear

Question the user thoroughly. Don't guess about anything that changes the
Makefile.

- Use the question tool if there is one. Ask in rounds of up to four
  questions, most important first.
- Offer concrete options based on the scan, with your recommendation first.
- Don't ask what the scan already answered.
- Follow up when an answer is vague or raises a new question.
- Always ask whether the project needs commands beyond the standard list.
  Suggest ones the scan points to, such as `build`, `clean`, `setup`,
  `db:migrate`, `generate` or `deploy`.

Cover each topic that the scan left open:

| Topic | What to settle |
| --- | --- |
| Scope | One Makefile, or one per package in a monorepo |
| Tools | Which tool wins when there are two, and what to do when one is missing |
| Running | What dev and prod mean here, ports, env files, services needed first |
| Tests | Which types exist, which need services, which `test` should include |
| Release | Existing method, or which one to implement (see "Release target"). Version source, branches, files to ship, where it deploys |
| Platforms | macOS, Linux, Windows, CI |
| Existing commands | What to keep, rename or remove, and what calls them |
| Safety | Which commands need a confirmation |

Stop asking when every planned target has a known command and no open
question would change the file. Then show the final target list and get a
clear yes before writing.

## 3. Write the Makefile

### Settings go at the top

- Put every value a user may want to change in one block at the top: ports,
  environment, branches, versions, paths and tool names.
- Mark the block with a clear banner. Group related values and align the
  `=` signs.
- Use full, descriptive names: `RELEASE_BRANCH`, not `RB`.
- Give each setting a `## NAME: description` comment.
- Use `?=` for values the user can override, and `:=` for fixed or computed
  values. Put computed values in a separate block below the settings.
- Never put secrets here. Read them from the environment or an ignored
  `.env`.

### Comments are the help text

`make help` prints the comments from the whole Makefile. Don't keep a
second, hand-written list.

- `##@ Section` starts a section.
- `## name: description` documents a setting or a target.
- A single `#` is an internal note. `help` doesn't print it.

Every setting and target needs a `##` comment. Say what it does in plain
words, in one line.

### Layout to follow

```make
# ==============================================================================
#  SETTINGS: change these here, or per run: make run:dev PORT=4000
# ==============================================================================

##@ Settings

## PORT: Port the dev server listens on
PORT           ?= 3000

## RELEASE_BRANCH: Branch that releases are cut from
RELEASE_BRANCH ?= main

# ==============================================================================
#  COMMANDS
# ==============================================================================

.DEFAULT_GOAL := help
.PHONY: help lint\:check

##@ General

## help: Show this list
help:
	@awk '/^##@ / { printf "\n%s\n", substr($$0, 5); next } \
		/^## / { s = substr($$0, 4); i = index(s, ": "); \
		if (i) printf "  %-20s %s\n", substr(s, 1, i - 1), substr(s, i + 2) }' \
		$(firstword $(MAKEFILE_LIST))

##@ Code quality

## lint:check: Report lint problems without changing files
lint\:check:
	<the project's lint command>
```

If the Makefile includes other `.mk` files with commands, pass
`$(MAKEFILE_LIST)` to `awk` instead, so `help` lists those too. Leave out
`.env` files.

### Technical rules

- Escape colons in target names and in `.PHONY`: `lint\:check:`. Users still
  type `make lint:check`.
- To call a colon target from another target, use
  `@$(MAKE) --no-print-directory lint:check`. Don't list it as a
  prerequisite.
- Mark every command target `.PHONY`.
- Support GNU Make 3.81, the version macOS ships.
- Indent recipes with tabs.
- Prefer the project's own scripts and the commands CI runs.
- Let failures fail. Don't hide errors with `|| true` or a leading `-`.
- Don't install a tool without asking.

### If a Makefile already exists

- Keep its targets, settings and style. Add only what is missing.
- Ask before you rename, move or change anything. CI, scripts or docs may
  depend on it.

### Release target

**If the project has a release method,** wrap it. Don't replace it.

**If it has none,** don't invent one and don't skip the target silently. Ask
the user which method to implement:

| Option | Fits | What it does |
| --- | --- | --- |
| Open AIQ flow | GitHub projects that deploy or ship built files | Release branch, tag and draft release, shipped by merging a PR into `deploy` |
| Simple tag | Small projects and libraries | Check, bump the version, tag, push, create a GitHub release |
| Release tool | Projects that suit an ecosystem tool, such as Changesets or GoReleaser | The tool handles versions, changelog and publishing |
| Custom | Anything else | The user describes the steps |
| None | Projects that don't release | Leave the target out |

Recommend one, and say why it fits this project. Prefer the Open AIQ flow
when the project is on GitHub, deploys somewhere, and wants a review step
before shipping. Prefer the simple tag when that would be too much setup.

Then ask about anything still open: where the version lives, the first
version, which files to build, where it deploys, who approves, and how to
roll back.

#### Open AIQ flow

Reference: https://github.com/open-aiq/backend. Read the current files
before you implement it, because they may have changed:

- `scripts/release.sh`: the shared release script
- `scripts/release.config.sh`: per-project version and build steps
- `scripts/cd.sh` and `scripts/cd.mk`: the publish and deploy steps
- `.github/workflows/release-pr.yml`, `release.yml` and `deploy.yml`

How it works:

1. `make release version=<major|minor|patch|x.y.z> info="<1-3 words>"` runs
   locally from `main`.
2. It checks the branch, commit and version, then asks for confirmation.
3. It works in a temporary Git worktree, so uncommitted work is untouched.
   There it sets the version, runs the CI checks and builds the files.
4. It commits, tags, and pushes `release/vX.Y.Z` with its tag. It then
   creates a draft GitHub release with the files and their checksums.
5. GitHub Actions opens a PR from that branch into `deploy`.
6. Merging the PR publishes the release and deploys it. Actions never
   rebuilds the release files.
7. Actions merges `deploy` back into `main`.

`DRY_RUN=1` runs every step up to the tag, then removes the branch and tag.

Adapt it. Don't copy it unchanged:

- Write a new `release.config.sh` for this project's version files, build
  and deployment.
- Replace `make ci` with this project's checks if it has no `ci` target.
- Remove the parts that only serve Open AIQ: the version registry check
  (`check-version-registry.sh`) and the docs site steps (`cd:docs`,
  `cd:preview`), including their workflow steps.
- Check the source repository's licence before copying code.

Tell the user what it needs before they choose it:

- an authenticated `gh` CLI
- a `deploy` branch
- a GitHub App, with its ID saved as the variable `RELEASE_APP_ID` and its
  key as the secret `RELEASE_APP_KEY`
- branch protection on `deploy` that requires `release-guard`, with PRs
  merged by merge commit

Write the files only. Ask before creating branches, secrets, a GitHub App or
branch protection.

#### Rules for every method

Before it changes anything, the target must:

1. stop if the branch is wrong, or if uncommitted work could enter the
   release
2. show the new version and ask for confirmation

It must also run the format, lint and test checks that exist before it tags
or pushes anything.

## 4. Verify

1. Run `make help`. Confirm every setting and target is listed.
2. Run `make --dry-run <target>` for every target except `release`.
3. Run the lint, format and test checks for real. If one fails, say whether
   the Makefile or the existing code is the cause.
4. Never run `release`. Run the `fix` targets only if the user asks, because
   they rewrite source files.

## 5. Report

Keep it short:

- a table of each target and the command it runs
- targets skipped, and why
- which targets you ran, and the results
