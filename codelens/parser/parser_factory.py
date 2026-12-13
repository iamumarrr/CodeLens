"""Factory for language parsers."""
from .python_parser import PythonParser

class ParserFactory:
    """Create parser by language."""
    @staticmethod
    def create(language='python'):
        """Return supported parser."""
        if language != 'python':
            raise ValueError('Unsupported language')
        return PythonParser()
