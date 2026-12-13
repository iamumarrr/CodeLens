"""Restricted extraction of a return expression into a helper."""
import ast
import builtins
from .refactorer import RefactorCommand, function_at, valid_name

class ExtractMethodCommand(RefactorCommand):
    """Extract a pure arithmetic return expression into a module helper."""
    def __init__(self,function,helper):
        self.function,self.helper=function,helper

    def transform(self,source):
        """Extract final return expression; reject unsafe or ambiguous forms."""
        tree=ast.parse(source)
        func=function_at(tree,self.function)
        if not valid_name(self.helper) or self.helper in vars(builtins) or any(self.helper==getattr(n,'id',None) or self.helper==getattr(n,'name',None) or self.helper==getattr(n,'arg',None) or isinstance(n,(ast.Import,ast.ImportFrom,ast.Global,ast.Nonlocal)) for n in ast.walk(tree)):
            raise ValueError('Helper name conflict or unsupported module bindings')
        final=func.body[-1]
        if not isinstance(final,ast.Return) or final.value is None or final.lineno!=final.end_lineno:
            raise ValueError('Select a function ending in a single-line return expression')
        allowed=(ast.BinOp,ast.UnaryOp,ast.Name,ast.Load,ast.Constant,ast.operator,ast.unaryop)
        if not all(isinstance(n,allowed) for n in ast.walk(final.value)) or not isinstance(final.value,(ast.BinOp,ast.UnaryOp)):
            raise ValueError('Only arithmetic expressions are supported')
        names=list(dict.fromkeys(n.id for n in ast.walk(final.value) if isinstance(n,ast.Name)))
        args=', '.join(names)
        lines=source.splitlines(keepends=True)
        line=lines[final.lineno-1]
        indent=line[:len(line)-len(line.lstrip())]
        if not line.lstrip().startswith('return '):
            raise ValueError('Unsupported inline return')
        expr=ast.get_source_segment(source,final.value)
        lines[final.lineno-1]=f'{indent}return {self.helper}({args})\n'
        return ''.join(lines).rstrip()+f'\n\n\ndef {self.helper}({args}):\n    return {expr}\n'
