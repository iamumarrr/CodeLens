"""Source metrics."""
import ast

def complexity(node):
    """Estimate McCabe complexity using common decision nodes."""
    score = 1
    for item in ast.walk(node):
        if isinstance(item, (ast.If, ast.IfExp, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.Match)):
            score += 1
        elif isinstance(item, ast.BoolOp):
            score += len(item.values) - 1
        elif isinstance(item, ast.comprehension):
            score += 1 + len(item.ifs)
    return score

def span(node):
    """Physical source line span."""
    return node.end_lineno - node.lineno + 1

def metrics(project):
    """Return per-module and aggregate metrics."""
    modules = []
    for mod in project.modules:
        modules.append({'module': mod.name, 'loc': len(mod.source.splitlines()), 'classes': len(mod.classes), 'methods': len(mod.methods), 'coupling': len(mod.imports), 'complexities': [{'name': n.name, 'line': n.lineno, 'value': complexity(n)} for n in mod.methods]})
    return {'loc': sum(m['loc'] for m in modules), 'classes': sum(m['classes'] for m in modules), 'methods': sum(m['methods'] for m in modules), 'modules': modules}
