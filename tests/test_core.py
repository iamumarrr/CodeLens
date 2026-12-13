import ast
import pytest
from codelens.parser.parser_factory import ParserFactory
from codelens.analyzer.metrics import metrics, complexity
from codelens.analyzer.smell_detector import SmellDetector
from codelens.refactor.rename import RenameCommand
from codelens.refactor.extract_method import ExtractMethodCommand
from codelens.refactor.refactorer import RefactorCommand
from codelens.cli.main import analyze
from codelens.git_ops.repo_manager import RepoManager

SOURCE='import os\nimport sys\nclass A:\n    def a(self):\n        return 1\n    def b(self):\n        return 2\ndef total(a,b):\n    x = a*b\n    return x + 2\n'

def test_parse_metrics(tmp_path):
    (tmp_path/'a.py').write_text(SOURCE)
    (tmp_path/'bad.py').write_text('def :')
    p=ParserFactory.create().parse(tmp_path)
    assert len(p.errors)==1
    assert metrics(p)['methods']==3
    assert metrics(p)['modules'][0]['coupling']==2
    with pytest.raises(ValueError):ParserFactory.create('java')

def test_rules(tmp_path):
    for name in ('a','b'):(tmp_path/f'{name}.py').write_text(SOURCE)
    p=ParserFactory.create().parse(tmp_path)
    s=SmellDetector({'method_lines':2,'class_methods':1,'coupling':1}).detect(p)
    assert {x['kind'] for x in s}=={'Long Method','God Class','High Coupling','Duplicate Code'}
    with pytest.raises(ValueError):SmellDetector({'coupling':0})

def test_complexity():
    assert complexity(ast.parse('def f(x):\n if x and x>1: return 1\n return 0').body[0])==3

def test_rename_undo(tmp_path):
    f=tmp_path/'a.py';f.write_text(SOURCE);j=tmp_path/'undo.json'
    RenameCommand('total','x','subtotal').execute(f,j)
    assert 'return subtotal + 2' in f.read_text()
    RefactorCommand.undo(j)
    assert f.read_text()==SOURCE
    with pytest.raises(ValueError):RenameCommand('total','x','a').transform(SOURCE)

def test_extract_undo(tmp_path):
    source='def total(a,b):\n    x = a*b\n    return x + 2\n'
    f=tmp_path/'a.py';f.write_text(source);j=tmp_path/'undo.json'
    ExtractMethodCommand('total','add_fee').execute(f,j)
    old,new={},{};exec(source,old);exec(f.read_text(),new)
    assert old['total'](3,4)==new['total'](3,4)
    with pytest.raises(ValueError):ExtractMethodCommand('total','add_fee').transform(f.read_text())
    RefactorCommand.undo(j);assert f.read_text()==source

def test_changed_source(tmp_path):
    f=tmp_path/'a.py';f.write_text(SOURCE);j=tmp_path/'undo.json'
    RenameCommand('total','x','subtotal').execute(f,j);f.write_text('changed')
    with pytest.raises(ValueError):RefactorCommand.undo(j)

def test_report(tmp_path):
    (tmp_path/'a.py').write_text(SOURCE)
    out=tmp_path/'output';data=analyze(tmp_path,out)
    assert data['metrics']['classes']==1
    assert 'class "a.A"' in (out/'classes.puml').read_text()
    assert (out/'report.txt').exists()

def test_invalid_url():
    with pytest.raises(ValueError):RepoManager().clone('file:///tmp/repo','x')
