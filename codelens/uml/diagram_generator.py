"""PlantUML source generation."""
import ast
import json

class DiagramGenerator:
    """Write class and import dependency diagrams."""
    def generate(self,project,out):
        """Return generated file paths."""
        out.mkdir(parents=True,exist_ok=True)
        classes=['@startuml','skinparam classAttributeIconSize 0']
        records=[(m,n,f'C{i}') for i,(m,n) in enumerate((m,n) for m in project.modules for n in m.classes)]
        lookup={}
        for m,n,key in records:
            lookup.setdefault(n.name,[]).append(key)
            classes.append(f'class {json.dumps(m.name+"."+n.name)} as {key} {{')
            attrs=set()
            for item in ast.walk(n):
                if isinstance(item,ast.Attribute) and isinstance(item.value,ast.Name) and item.value.id=='self' and isinstance(item.ctx,ast.Store):
                    attrs.add(item.attr)
            for item in n.body:
                if isinstance(item,(ast.Assign,ast.AnnAssign)):
                    targets=item.targets if isinstance(item,ast.Assign) else [item.target]
                    attrs.update(t.id for t in targets if isinstance(t,ast.Name))
            classes.extend('  '+a for a in sorted(attrs))
            classes.extend('  '+x.name+'()' for x in n.body if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)))
            classes.append('}')
        for _,n,key in records:
            for base in n.bases:
                name=ast.unparse(base).split('.')[-1]
                if len(lookup.get(name,[]))==1:
                    classes.append(f'{lookup[name][0]} <|-- {key}')
            for item in ast.walk(n):
                if isinstance(item,ast.Assign) and isinstance(item.value,ast.Call) and isinstance(item.value.func,ast.Name):
                    name=item.value.func.id
                    if any(isinstance(t,ast.Attribute) and isinstance(t.value,ast.Name) and t.value.id=='self' for t in item.targets) and len(lookup.get(name,[]))==1:
                        classes.append(f'{key} --> {lookup[name][0]}')
        package=['@startuml']
        names=sorted({m.name for m in project.modules}|{i for m in project.modules for i in m.imports})
        ids={name:f'M{i}' for i,name in enumerate(names)}
        package.extend(f'package {json.dumps(n)} as {ids[n]}' for n in names)
        package.extend(f'{ids[m.name]} ..> {ids[i]}' for m in project.modules for i in sorted(m.imports) if i!=m.name)
        paths=[]
        for name,lines in [('classes',classes),('packages',package)]:
            path=out/(name+'.puml'); path.write_text('\n'.join(lines+['@enduml'])+'\n',encoding='utf-8'); paths.append(path)
        return paths
