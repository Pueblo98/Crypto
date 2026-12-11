"""Build the PowerPoint with editable native charts and embedded Excel data."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output', type=Path, help='new .pptx file')
    output = p.parse_args().output.resolve()
    if output.suffix.lower() != '.pptx' or output.exists():
        p.error('Choose a new file with the .pptx extension')
    runtime = Path(os.environ.get('ARTIFACT_DEPENDENCIES', Path.home() / '.cache/codex-runtimes/codex-primary-runtime/dependencies'))
    skill = Path(os.environ.get('PRESENTATIONS_SKILL', Path.home() / '.codex/plugins/cache/openai-primary-runtime/presentations/26.1130.10127/skills/presentations'))
    env = dict(os.environ, RUNTIME_NODE_MODULES=str(runtime / 'node/node_modules'), PRESENTATIONS_SKILL=str(skill), ARTIFACT_DEPENDENCIES=str(runtime))
    with TemporaryDirectory(prefix='agent-wallet-deck-') as name:
        work = Path(name)
        draft, final = work / 'draft.pptx', work / 'final.pptx'
        source_map = work / 'chart-sources.json'
        shutil.copyfile(HERE / 'chart-sources.json', source_map)
        subprocess.run([runtime / 'node/bin/node', HERE / 'build.mjs', draft], env=env, check=True)
        subprocess.run([runtime / 'python/bin/python', skill / 'container_tools/materialize_literal_chart_workbooks.py', draft, final,
                        '--workspace', work, '--receipt', work / 'receipt.json', '--chart-sources', source_map,
                        '--presentation-font', 'Arial'], env=env, check=True, stdout=subprocess.DEVNULL)
        output.parent.mkdir(exist_ok=True, parents=True)
        with final.open('rb') as src, output.open('xb') as dest:
            shutil.copyfileobj(src, dest)
    print(f'Saved {output}')


if __name__ == '__main__':
    main()
