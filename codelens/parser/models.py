"""Shared source model."""
from dataclasses import dataclass
from pathlib import Path
import ast

@dataclass
class Module:
    """Parsed source file."""
    path: Path
    name: str
    source: str
    tree: ast.Module

    @property
    def imports(self):
        """Return unique imported module names."""
        result = set()
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Import):
                result.update(a.name for a in node.names)
            elif isinstance(node, ast.ImportFrom):
                result.add('.' * node.level + (node.module or ''))
        return result

    @property
    def classes(self):
        """All class definitions."""
        return [n for n in ast.walk(self.tree) if isinstance(n, ast.ClassDef)]

    @property
    def methods(self):
        """All function and method definitions."""
        return [n for n in ast.walk(self.tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]

@dataclass
class Project:
    """Parsed modules and recoverable errors."""
    modules: list[Module]
    errors: list[str]
