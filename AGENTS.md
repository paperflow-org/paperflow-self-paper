# AGENTS.md

Guide for coding agents working in this repository. The overview is in `README.md`.

## What this is

A Paperflow study about Paperflow, and the paper that draws on it (`papers/paperflow/`). It is a research record, not a software project: there is no build and no test suite. The content is YAML and Markdown, managed through the `paperflow` CLI (`paperflow-org/paperflow`, installed as `paperflow` on this machine).

## Commands

Run these to check the repository. They only read files:

- `paperflow validate`: structure, recorded hashes and verdicts for the study. It should report 0 errors; its warnings (unverified sources, unsorted materials) are content to review, not failures.
- `paperflow paper validate papers/paperflow`: the paper folder.
- `paperflow verify` checks recorded hashes only. `paperflow status` and `paperflow paper status` show verdicts, the stage of each hypothesis and what needs attention.

Do not run these unless the owner asks, because they write files: `paperflow manifest` and `paperflow seal` (fill in hash fields), `paperflow paper snapshot` (tags a version in Git), `paperflow paper export` (writes an export index).

## Layout

- `STUDY.yaml`, `TEAM.yaml`, `PLAN.yaml`: study metadata, team, hypothesis assignments.
- `hypotheses/H-NNN.yaml`, `innovations/I-NNN.yaml`: the records.
- `sources/S-NNN/`: `source.yaml` for each source, plus a copy only where the licence allows one (`license_note` says which).
- `papers/paperflow/`: `PAPER.yaml`, `scope.yaml`, `materials.yaml`, `outline.yaml`, `text.md`, and `reviews/` and `snapshots/`.
- `notes/study-design.md`: deferred study ideas, not an approved design.
- `presentation/`, `products/`, `data/` and `rules/`. `data/` and `rules/` are empty.
- `.paperflow/`: the CLI's local registry, gitignored. Do not commit it.
- `Dockerfile`, `.dockerignore`: the static site build (see the README). The image copies the working tree, so build from a committed state.

## Conventions

- The study is deferred: `README.md` and `notes/study-design.md` say no data has been collected and no verdict is recorded. Do not record a verdict or collect data on the owner's behalf. The CLI never records or changes a verdict itself, and `validate` warns when a recorded verdict disagrees with its decision rule.
- A new source is a new `sources/S-NNN/` folder with a `source.yaml`. Follow each source's `license_note`: where it says no copy is stored, keep the source link-only and do not add one.
- Claims in `papers/paperflow/text.md` cite sources as `pf:S-NNN`; `paper validate` checks these citations.
- Paperflow never writes to a study from a paper, and never typesets.

## Traps

- A file whose hash is recorded (a stored source copy, a frozen rule) changes what `paperflow validate` reports. Re-hash with `manifest` or `seal` only when the change is intended.
- The README's Layout section and the directory listing should match. When you add a directory, update the README's list.

## Do not touch

- `LICENSE` (CC BY 4.0).
- Stored source copies (`sources/S-NNN/original.*`, `text.txt`) except when a source is added or corrected on purpose.
