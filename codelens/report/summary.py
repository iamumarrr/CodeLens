"""Text and JSON reporting."""
import json

def write_report(out, metrics, smells, errors, diagrams):
    """Persist structured and readable results."""
    data=dict(metrics=metrics,smells=smells,errors=errors,diagrams=[str(p) for p in diagrams])
    (out/'report.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
    lines=['CodeLens Lite',f"LOC: {metrics['loc']} | Classes: {metrics['classes']} | Functions: {metrics['methods']}",f'Smells: {len(smells)}']
    lines.extend(f"{s['kind']} | {s['module']}:{s['line']} | {s['detail']} | {s['suggestion']}" for s in smells)
    lines.extend('Skipped: '+e for e in errors)
    lines.extend('Diagram: '+str(p) for p in diagrams)
    (out/'report.txt').write_text('\n'.join(lines),encoding='utf-8')
    return data
