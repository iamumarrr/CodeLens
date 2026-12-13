"""Conservative local-variable rename."""
import ast
from .refactorer import RefactorCommand, function_at, valid_name

class RenameCommand(RefactorCommand):
    """Rename a simple local variable inside a top-level function."""
    def __init__(self,function,old,new):
        self.function,self.old,self.new=function,old,new

    def transform(self,source):
        """Preserve comments and strings using AST source positions."""
        if not valid_name(self.new) or not valid_name(self.old):
            raise ValueError('Invalid identifier')
        func=function_at(ast.parse(source),self.function)
        nodes=list(ast.walk(func))
        if any(isinstance(n,(ast.Global,ast.Nonlocal,ast.Lambda,ast.ClassDef,ast.ListComp,ast.SetComp,ast.DictComp,ast.GeneratorExp,ast.Import,ast.ImportFrom,ast.ExceptHandler,ast.Match,ast.JoinedStr,ast.Delete)) or (isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n is not func) for n in nodes):
            raise ValueError('Unsupported scope or binding')
        if any(isinstance(n,ast.Name) and n.id in {'locals','globals','eval','exec','vars','dir'} for n in nodes):
            raise ValueError('Dynamic name lookup is unsupported')
        if any(isinstance(n,ast.arg) and n.arg in {self.old,self.new} for n in nodes):
            raise ValueError('Parameter rename is unsupported')
        if any(isinstance(n,ast.Name) and n.id==self.new for n in nodes):
            raise ValueError('Target name already used')
        targets=[n for stmt in func.body for n in ast.walk(stmt) if isinstance(n,ast.Name) and n.id==self.old]
        if not targets or not any(isinstance(n.ctx,ast.Store) for n in targets):
            raise ValueError('Select an assigned local variable')
        lines=source.splitlines(keepends=True)
        positions={(n.lineno,len(lines[n.lineno-1].encode('utf-8')[:n.col_offset].decode('utf-8'))) for n in targets}
        for row,col in sorted(positions,reverse=True):
            line=lines[row-1]
            if line[col:col+len(self.old)]!=self.old:
                raise ValueError('Unsupported token location')
            lines[row-1]=line[:col]+self.new+line[col+len(self.old):]
        return ''.join(lines)
