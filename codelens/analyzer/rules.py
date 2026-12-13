"""Independent smell detection strategies."""
import ast
from .metrics import complexity, span

DEFAULTS = {'method_lines':30, 'complexity':10, 'class_methods':15, 'class_lines':400, 'coupling':8, 'duplicate_lines':5}

def finding(kind, mod, line, detail, suggestion):
    """Create a report record."""
    return dict(kind=kind, module=mod.name, line=line, detail=detail, suggestion=suggestion)

class LongMethodRule:
    """Detect lengthy or complex functions."""
    def detect(self, project, cfg):
        """Yield findings."""
        for mod in project.modules:
            for n in mod.methods:
                if span(n)>cfg['method_lines'] or complexity(n)>cfg['complexity']:
                    yield finding('Long Method',mod,n.lineno,f'{n.name}: {span(n)} lines, CC {complexity(n)}','Extract Method')

class GodClassRule:
    """Detect oversized classes."""
    def detect(self, project, cfg):
        """Yield findings."""
        for mod in project.modules:
            for n in mod.classes:
                count=sum(isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)) for x in n.body)
                if count>cfg['class_methods'] or span(n)>cfg['class_lines']:
                    yield finding('God Class',mod,n.lineno,f'{n.name}: {count} methods, {span(n)} lines','Extract Class')

class CouplingRule:
    """Detect excessive unique imports."""
    def detect(self, project, cfg):
        """Yield findings."""
        for mod in project.modules:
            if len(mod.imports)>cfg['coupling']:
                yield finding('High Coupling',mod,1,f'{len(mod.imports)} imports','Separate responsibilities')

class DuplicateRule:
    """Detect repeated normalized nonblank line blocks."""
    def detect(self, project, cfg):
        """Yield nonoverlapping repeated blocks."""
        seen={}
        width=cfg['duplicate_lines']
        for mod in project.modules:
            lines=[(i,s.strip()) for i,s in enumerate(mod.source.splitlines(),1) if s.strip() and not s.lstrip().startswith('#')]
            last=0
            for i in range(len(lines)-width+1):
                block=tuple(s for _,s in lines[i:i+width])
                start,end=lines[i][0],lines[i+width-1][0]
                old=seen.get(block)
                if old is None:
                    seen[block]=(mod.name,start,end)
                elif start>last and (old[0]!=mod.name or old[2]<start):
                    yield finding('Duplicate Code',mod,start,f'Matches {old[0]}:{old[1]}','Extract shared helper')
                    last=end
