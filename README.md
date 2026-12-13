# CodeLens Lite
SCD semester project implementation starter (Python 3.10+, Git). No runtime third-party dependencies. Analyze source without executing it. AI assistance must be acknowledged; team must understand and adapt code.

## Windows quick start (PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -e '.[dev]'
.venv\Scripts\codelens.exe analyze demo --out output --config demo/thresholds.json
```
Alternatively use `python -m codelens.cli.main` instead of `codelens` from the project root.

## Live demonstration
```text
codelens clone https://github.com/OWNER/REPO.git workspace/repo
codelens branches workspace/repo
codelens pull workspace/repo
codelens analyze workspace/repo --out output/repo
codelens analyze demo --out output/demo --config demo/thresholds.json
codelens rename demo/sample.py calculate x subtotal
codelens undo
codelens extract demo/sample.py calculate add_tax
codelens undo
```
Replace OWNER/REPO with instructor-approved public repository. Create workspace first. Private repositories require configured Git credentials. Refactoring is opt-in; use disposable working copies and commit first. Only one active undo journal per path; use distinct `--journal` paths for independent edits. Render `.puml` files using PlantUML. Report JSON contains detailed per-function complexity and per-module coupling. Text report contains aggregate counts and smell details.

## Quality gates
```text
pytest --cov=codelens.parser --cov=codelens.analyzer --cov=codelens.refactor --cov-fail-under=70
black codelens tests
pylint codelens --fail-under=8
black --check codelens tests
```
CI workflow included; Pylint/Black not verified in generation environment. Do not claim passing CI until actual GitHub run succeeds. No remote repo or PRs created.

## Limitations
Rename supports simple assigned local variables in top-level synchronous functions. Extract supports final single-line arithmetic expressions in top-level functions, not arbitrary method blocks. Dynamic behavior, introspection and unusual bindings may affect semantic equivalence; review diffs and run original tests. Undo uses a local journal, not a multi-operation transaction. AST association/inheritance resolution is heuristic; import dependencies use literal names, not full Python import resolution. Complexity is an estimate including nested nodes; LOC is physical lines. Duplicate detection uses normalized nonblank source lines. No remote Git or 5,000 LOC stress test was performed. Challenge features not included. Case study and real GitHub evidence must be completed by team.
