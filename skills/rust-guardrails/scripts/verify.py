#!/usr/bin/env python3
"""Run conservative Cargo verification. Does not install tools or fix files."""
import argparse
import pathlib
import shlex
import shutil
import subprocess
import sys


def commands(args):
    if args.package:
        scope = [item for pkg in args.package for item in ('--package', pkg)]
        fmt_cmd = ['cargo', 'fmt', *scope, '--', '--check']
    else:
        scope = ['--workspace']
        fmt_cmd = ['cargo', 'fmt', '--all', '--', '--check']
    common = [*scope]
    if not args.unlocked:
        common.append('--locked')
    if args.offline:
        common.append('--offline')
    if args.no_default_features:
        common.append('--no-default-features')
    if args.all_features:
        common.append('--all-features')
    elif args.features:
        common += ['--features', ','.join(args.features)]
    if args.target:
        common += ['--target', args.target]
    result = [
        fmt_cmd,
        ['cargo', 'check', *common, '--all-targets'],
        ['cargo', 'clippy', *common, '--all-targets', '--', '-D', 'warnings'],
    ]
    if args.mode == 'full':
        result.append(['cargo', 'test', *common])
    return result


def parse(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', default='.', help='Cargo workspace or member directory')
    parser.add_argument('--package', '-p', action='append', default=[], help='Check specific workspace package(s) instead of --workspace')
    parser.add_argument('--mode', choices=['quick', 'full'], default='full')
    parser.add_argument('--offline', action='store_true', help='Pass --offline to build/test commands')
    parser.add_argument('--unlocked', action='store_true', help='Allow dependency resolution and lockfile updates')
    parser.add_argument('--no-default-features', action='store_true')
    features = parser.add_mutually_exclusive_group()
    features.add_argument('--features', action='append', default=[], help='Repeat for supported feature groups')
    features.add_argument('--all-features', action='store_true', help='Only for compatible feature sets')
    parser.add_argument('--target', help='Target triple (must already be supported)')
    parser.add_argument('--dry-run', action='store_true', help='Print commands without executing')
    return parser.parse_args(argv)


def main(argv=None):
    args = parse(argv)
    project = pathlib.Path(args.project).resolve()
    if not (project / 'Cargo.toml').is_file():
        print(f'ERROR: Cargo.toml not found in {project}', file=sys.stderr)
        return 2
    steps = commands(args)
    if args.dry_run:
        for cmd in steps:
            print(shlex.join(cmd))
        return 0
    if not shutil.which('cargo'):
        print('ERROR: cargo not found; use the repository toolchain.', file=sys.stderr)
        return 2
    for index, cmd in enumerate(steps):
        print(f'RUN: {shlex.join(cmd)}', flush=True)
        try:
            result = subprocess.run(cmd, cwd=project, check=False)
        except OSError as exc:
            print(f'ERROR: {exc}', file=sys.stderr)
            return 2
        if result.returncode:
            print(f'FAIL: {cmd[1]} (exit {result.returncode})', flush=True)
            for remaining in steps[index + 1:]:
                print(f'NOT RUN: {shlex.join(remaining)}')
            return 1
        print(f'PASS: {cmd[1]}', flush=True)
    print(f'PASS: all {len(steps)} selected checks; not a proof of correctness.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
