"""Command-line interface."""
import argparse
import json
from pathlib import Path
from codelens.git_ops.repo_manager import RepoManager
from codelens.parser.parser_factory import ParserFactory
from codelens.analyzer.metrics import metrics
from codelens.analyzer.smell_detector import SmellDetector
from codelens.uml.diagram_generator import DiagramGenerator
from codelens.report.summary import write_report
from codelens.refactor.rename import RenameCommand
from codelens.refactor.extract_method import ExtractMethodCommand
from codelens.refactor.refactorer import RefactorCommand


def analyze(root,out,config=None):
    """Analyze local source without executing it."""
    if not root.is_dir():
        raise ValueError('Repository directory does not exist')
    project=ParserFactory.create().parse(root)
    diagrams=DiagramGenerator().generate(project,out)
    return write_report(out,metrics(project),SmellDetector(config).detect(project),project.errors,diagrams)


def main():
    """Dispatch user commands."""
    parser=argparse.ArgumentParser(prog='codelens')
    sub=parser.add_subparsers(dest='command',required=True)
    scan=sub.add_parser('analyze');scan.add_argument('root',type=Path);scan.add_argument('--out',type=Path,default=Path('output'));scan.add_argument('--config',type=Path)
    clone=sub.add_parser('clone');clone.add_argument('url');clone.add_argument('target',type=Path)
    for command in ('pull','branches'):
        sub.add_parser(command).add_argument('target',type=Path)
    for command in ('rename','extract'):
        ref=sub.add_parser(command);ref.add_argument('file',type=Path);ref.add_argument('function');ref.add_argument('name');
        if command=='rename':ref.add_argument('new')
        ref.add_argument('--journal',type=Path,default=Path('.codelens-undo.json'))
    sub.add_parser('undo').add_argument('--journal',type=Path,default=Path('.codelens-undo.json'))
    args=parser.parse_args()
    try:
        if args.command=='analyze':
            cfg=json.loads(args.config.read_text()) if args.config else None
            data=analyze(args.root,args.out,cfg); print(f"Found {len(data['smells'])} smells; reports in {args.out}")
        elif args.command=='clone':print(RepoManager().clone(args.url,args.target))
        elif args.command in ('pull','branches'):print(getattr(RepoManager(),args.command)(args.target))
        elif args.command=='undo':RefactorCommand.undo(args.journal);print('Restored original source')
        else:
            root=args.file.parent
            before=metrics(ParserFactory.create().parse(root))
            cmd=RenameCommand(args.function,args.name,args.new) if args.command=='rename' else ExtractMethodCommand(args.function,args.name)
            cmd.execute(args.file,args.journal)
            after=metrics(ParserFactory.create().parse(root))
            print(json.dumps({'before':before,'after':after},indent=2))
    except (ValueError,OSError,SyntaxError,UnicodeError) as exc:
        parser.exit(1,f'Error: {exc}\n')

if __name__=='__main__':
    main()
