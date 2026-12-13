"""Command execution with persistent, guarded undo."""
import hashlib
import json
from pathlib import Path
import ast


def digest(source):
    """Hash a source string."""
    return hashlib.sha256(source.encode()).hexdigest()

class RefactorCommand:
    """Base command with validation and rollback record."""
    def transform(self, source):
        """Return updated source."""
        raise NotImplementedError

    def execute(self, path, journal):
        """Validate before replacing the source; preserve original bytes."""
        path, journal = Path(path).resolve(), Path(journal)
        original = path.read_bytes()
        before = original.decode('utf-8')
        after = self.transform(before)
        compile(after, str(path), 'exec')
        if before == after:
            raise ValueError('No change')
        if journal.exists():
            raise ValueError('Undo or archive the previous journal first')
        journal.parent.mkdir(parents=True, exist_ok=True)
        journal.write_text(json.dumps({'path': str(path), 'before': original.hex(), 'after': digest(after)}),encoding='utf-8')
        path.write_bytes(after.encode('utf-8'))

    @staticmethod
    def undo(journal):
        """Restore exact bytes unless the source has changed."""
        journal=Path(journal)
        record=json.loads(journal.read_text(encoding='utf-8'))
        path=Path(record['path'])
        if digest(path.read_bytes().decode('utf-8'))!=record['after']:
            raise ValueError('Source changed after refactoring; refusing undo')
        path.write_bytes(bytes.fromhex(record['before']))
        journal.unlink()


def valid_name(name):
    """Reject invalid and reserved identifiers."""
    import keyword
    return name.isidentifier() and not keyword.iskeyword(name)


def function_at(tree, name):
    """Find a unique top-level synchronous function."""
    matches=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name]
    if len(matches)!=1:
        raise ValueError('Select a unique top-level function')
    return matches[0]
