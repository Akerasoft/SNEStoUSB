#!/usr/bin/env python3
"""Materialize a separate, clean experimental firmware workspace. Never overwrite."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE = ROOT / 'design-candidates' / 'suspend-v0.111'

def prepare(destination):
    destination = Path(destination).resolve()
    source = ROOT / 'firmware'
    if destination.exists() or destination == source or source in destination.parents:
        raise ValueError('Destination must be a new directory outside active firmware')
    manifest = json.loads((CANDIDATE / 'baseline-sha256.json').read_text())
    for name, expected in manifest.items():
        if hashlib.sha256((source / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Baseline changed: {name}')
    destination.mkdir(parents=True)
    for name in ('Makefile', 'build.ps1', 'LICENSE.txt'):
        shutil.copy2(source / name, destination / name)
    for name in ('LUFA', 'src', 'tests'):
        shutil.copytree(source / name, destination / name, ignore=shutil.ignore_patterns('.git', '__pycache__', 'obj'))
    for name in ('main.c', 'suspend_idle.h'):
        shutil.copy2(CANDIDATE / name, destination / 'src' / name)
    print(f'Experimental firmware workspace: {destination}')
    return destination

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, default=ROOT / 'suspend-candidate-v0.111')
    args = p.parse_args()
    prepare(args.output)
