from __future__ import annotations

import argparse
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description='Execute a notebook with the repository root as kernel cwd.')
    parser.add_argument('notebook', type=Path, help='input .ipynb path')
    parser.add_argument('output', type=Path, help='executed .ipynb output path')
    parser.add_argument('--timeout', type=int, default=-1, help='cell execution timeout in seconds; -1 disables it')
    parser.add_argument('--kernel-name', default='python3', help='Jupyter kernel name')
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    project_root = Path(__file__).resolve().parents[1]
    notebook_path = args.notebook if args.notebook.is_absolute() else project_root / args.notebook
    output_path = args.output if args.output.is_absolute() else project_root / args.output

    with notebook_path.open(encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)
    client = NotebookClient(
        nb,
        timeout=args.timeout,
        kernel_name=args.kernel_name,
        resources={'metadata': {'path': str(project_root)}},
    )
    client.execute()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open('w', encoding='utf-8') as f:
        nbformat.write(nb, f)
    print(f'executed {notebook_path} -> {output_path}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
