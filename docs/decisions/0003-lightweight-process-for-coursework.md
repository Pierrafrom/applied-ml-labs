# 0003. Lightweight process for coursework

Date: 2026-11-11. Status: accepted. Overrides, for this repository only, the global spec-driven and TDD defaults.

## Context

The three assignments are small, graded studies. The goal is learning the machine-learning method hands-on and producing a justified report, not shipping a maintained product. A full spec with numbered requirements, review rounds and test-first tasks (tried for INL1, 86 lines, then reviewed) costs more than the code it governs and takes the modeling away from the author.

## Decision

- **No spec tiers.** Each assignment has a one-page `PLAN.md` (problem, step checklist, frozen decisions, definition of done) and a `NOTES.md` decision log. Architecture decision records remain for repository-level choices (this folder).
- **Tests only where a silent bug corrupts results:** plumbing in `src/applied_ml/` (data loading and cleaning, leakage guards, score helpers). No tests for exploration, model fitting or plotting; use inline `assert` sanity checks in the notebook instead (shapes, label counts, no NaN).
- **No coverage gate.** Coverage is still printed.
- **Hands-on notebooks:** the notebook of each assignment is a skeleton. Plumbing is provided; the modeling cells are left to the author (marked `TODO`), and the reasoning lives in `NOTES.md` (single source for the report).
- Lint, typing and formatting rules are unchanged.

## Alternatives rejected

- Keeping specs for coursework: ceremony without a second reader beyond the author.
- No tests at all: the loader parsing bug found during INL1 review (2,821 modifier cells) shows plumbing errors are silent and would flow into every result.
- Fully solved notebooks written by Claude: defeats the purpose of the labs.

## Consequences

- Global rules (`rules/common/spec-driven-development.md`, systematic TDD, 80% coverage) do not apply here; the project `CLAUDE.md` says so.
- A requirement that matters must be written in `PLAN.md` or `NOTES.md`; there are no requirement ids to trace.

## Amendment (2026-11-27)

For INL1 the "hands-on notebooks" decision was not followed: on the author's request, Claude completed the modeling cells of the notebook, wrote the conclusions, filled most of `NOTES.md` and drafted the report. The decisions were discussed and validated by the author (see `NOTES.md` and the commit history, which carries `Co-Authored-By` trailers). The report states the use of AI tools.
