# Add CONTRIBUTING.md and MIT LICENSE

## Goal

Add two standard repository documents to the Notes app: a contributor guide that explains how to add a note, and a license file containing the MIT license text.

## Scope

- New file `CONTRIBUTING.md` at the repository root.
- New file `LICENSE` at the repository root.

## Out of scope

- Any change to `README.md` or `notes.txt` (including linking to the new files from the README).
- `CHANGELOG.md` and the second note in `notes.txt`, which are separate tasks currently in review.
- Tooling, tests, CI, or license headers in other files.
- The rule files referenced by the parent `AGENTS.md` (`docs/context/*`, `docs/progress-tracker.md`): they are not in this repository and lie outside the project boundary, so they were not consulted.

## Design

Two independent tasks, one per file, each starting from HEAD and each creating exactly one new file. They share no files, so they can be done and merged in any order.

### CONTRIBUTING.md

Short Markdown document:

- `# Contributing` heading and a brief intro: notes live in `notes.txt` at the root, one per line.
- `## Adding a note` with numbered steps: open `notes.txt`; append the note on its own line at the end; keep one note per line with no blank lines, without changing or reordering existing notes, and keep the trailing newline; commit with a short descriptive message and open for review.
- A fenced before/after example of `notes.txt`. The example is illustrative only; `notes.txt` itself is not edited.

### LICENSE

Plain-text canonical MIT License (SPDX `MIT`), verbatim: title line, copyright line, permission grant, notice condition, and the all-caps warranty disclaimer.

Copyright line: `Copyright (c) 2026 Notes app contributors`. The holder is a placeholder because the repository names no owner; it needs confirmation from the requester.

## Affected files

| File | Change |
|---|---|
| `CONTRIBUTING.md` | New |
| `LICENSE` | New |

## Verification

- Each task's diff adds exactly one file and modifies nothing else (`git status` / `git diff --stat`).
- `CONTRIBUTING.md` renders as valid Markdown, and its steps match the README's storage rule (one note per line in `notes.txt`).
- `LICENSE` matches the canonical MIT text word for word apart from the copyright line, and ends with a single trailing newline.
- `notes.txt` and `README.md` are unchanged from HEAD in both tasks.
