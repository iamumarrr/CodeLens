"""AST-based Python parser; never imports analyzed code."""
import ast
import tokenize
from pathlib import Path
from .models import Module, Project

class PythonParser:
    """Recover source structure."""
    def parse(self, root):
        """Parse files and retain diagnostics."""
        root = Path(root)
        modules, errors = [], []
        for path in sorted(root.rglob('*.py')):
            if path.is_symlink() or any(p in {'.git', '.venv', 'venv', '__pycache__'} for p in path.relative_to(root).parts):
                continue
            try:
                with tokenize.open(path) as stream:
                    source = stream.read()
                tree = ast.parse(source, filename=str(path))
                name = '.'.join(path.relative_to(root).with_suffix('').parts)
                modules.append(Module(path, name, source, tree))
            except (SyntaxError, OSError, UnicodeError) as exc:
                errors.append(f'{path}: {exc}')
        return Project(modules, errors)
