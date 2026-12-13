# Four-week implementation roadmap

| Week | Member A: integration | Member B: structure | Member C: quality | Exit gate |
|---|---|---|---|---|
| 1 | GitHub repo, protected main, issues, CLI contract, CI skeleton | Project model, AST prototype, use-case/package/class design review | Smell thresholds, command interface, case-study candidate | Instructor approval and parser reads one file |
| 2 | Git operations and CLI report | Full AST model, parse error handling | LOC, complexity, coupling, first two rules | Clone and analyze end to end; reviewed PRs |
| 3 | Integrate CLI, report and sequence diagrams | UML generation, dependency verification | Remaining rules, rename/extract/undo, state/timing diagrams | All mandatory features demonstrated; case study metrics collected |
| 4 | CI and release, README, demo rehearsal | Verify UML and document | Regression tests, formatting, lint and coverage | v1.0 tagged after genuine quality gates; all members ready for viva |

## Coordination
Nominate repository owner. Use feature branches, one issue per feature, reviewed PRs (different team member), and meaningful commits. Every member tests their own modules and reviews another. Use To do / In progress / Done board. Do not fabricate commit history or evidence.

## Case study
Choose instructor-approved 500–3,000 LOC open-source Python repository. Record URL, license and commit hash. Run baseline tests and save report. Manually address five distinct smell instances using named techniques. Apply automated rename and extract to two additional eligible cases. Save before/after snippets and rerun original tests; report failures honestly. Compare LOC, classes, methods, complexity, coupling and findings. If chosen source does not support restricted automated transformations, extend implementation safely or select another approved source.

## Acceptance backlog
M1 remote clone, pull, branches; invalid/private/network cases. M2 AST model with syntax-error recovery. M3 class members and inferred relationships. M4 module imports. M5 four configurable smells. M6 aggregate and per-function metrics. M7 two guarded transforms and undo. M8 text and JSON report. Test ~5,000 LOC, validate Black/Pylint, ensure >=70% core coverage, obtain real CI screenshots. Optional challenge features only after mandatory scope is stable.
