# Demo and viva
10 minutes: A (0–3 min) problem, requirements, Git and CLI; B (3–6 min) AST model, UML and patterns; C (6–9 min) smells, refactoring and tests; all (9–10 min) limitations and conclusion. Record offline demo using local fixture. Actual instructor-approved case study is separate.

| Question | Answer |
|---|---|
| Why AST? | Structured syntax without executing repository code. |
| What is cyclomatic complexity? | One plus decision paths; implementation estimates via common AST nodes. |
| Why Factory? | Separates parser selection from CLI. |
| Why Strategy? | Rules can be added or swapped independently. |
| Why Command? | Each transform implements execute and guarded undo via shared base. |
| How are duplicates found? | Hashable tuples of normalized nonblank lines; repeated windows are flagged. |
| How does undo work? | Original bytes stored in journal; hash prevents overwriting later changes. |
| Why restrict extraction? | Arbitrary control flow and scope preservation are difficult; only final arithmetic expressions are supported. |
| Does compile prove equivalence? | No. It validates syntax; original behavior requires regression tests. |
| How is coupling measured? | Number of distinct literal module imports. |
| Why layered architecture? | CLI orchestrates; parser, analysis, diagrams and refactors are separated. |
| What if Git fails? | Bounded subprocess, no interactive terminal prompt, actionable error. |
| What if a file has bad syntax? | Skip and log diagnostic; continue parsing other files. |
| What coverage was measured? | Eight local tests; 93% combined core package statement coverage. |
| What is still pending? | Real remote integration, approved case study, lint/format and GitHub process evidence. |
