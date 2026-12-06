#!/usr/bin/env python3
"""Prepare a clean clock-only experimental workspace; never overwrite active files."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE = ROOT / 'design-candidates' / 'clock-v0.114'


def prepare(destination):
    destination = Path(destination).resolve()
    source = ROOT / 'firmware'
    if destination.exists() or source in destination.parents:
        raise ValueError('Destination must be a new directory outside active firmware')
    manifest = json.loads((CANDIDATE / 'baseline-sha256.json').read_text())
    for name, expected in manifest.items():
        if hashlib.sha256((source / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Baseline changed: {name}')
    destination.mkdir(parents=True)
    for name in manifest:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / name, target)
    shutil.copy2(CANDIDATE / 'Makefile', destination / 'Makefile')
    shutil.copy2(CANDIDATE / 'main.c', destination / 'src' / 'main.c')
    print(f'Clock-only experimental workspace: {destination}')
    return destination


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'clock-candidate-v0.114')
    prepare(parser.parse_args().output)
