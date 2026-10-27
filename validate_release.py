#!/usr/bin/env python3
"""Validate an extracted slim install package; keep this tool in the dev repo."""
import argparse
from pathlib import Path
import sys

from validate_bundle import (CHECKSUM_FILE, PLUGIN, check_integrity,
                             check_structure, require)

PLUGIN_PATH = 'plugins/' + PLUGIN
FIXED_FILES = {'README.md', '.agents/plugins/marketplace.json',
               PLUGIN_PATH + '/plugin.json',
               PLUGIN_PATH + '/.codex-plugin/plugin.json'}


def allowed_file(rel):
    return (rel in FIXED_FILES or rel.startswith(PLUGIN_PATH + '/assets/')
            or rel.startswith(PLUGIN_PATH + '/skills/'))


def release_inventory(root):
    """Unlike development inventory, never hide .git, caches, or test folders."""
    files = {}
    parents = {'.agents', '.agents/plugins', 'plugins', PLUGIN_PATH,
               PLUGIN_PATH + '/.codex-plugin', PLUGIN_PATH + '/assets',
               PLUGIN_PATH + '/skills'}
    require(root.is_dir(), 'Release root is not a directory: {}'.format(root))
    for p in sorted(root.rglob('*')):
        rel = p.relative_to(root).as_posix()
        require(not p.is_symlink(), 'Symlink is not allowed: {}'.format(rel))
        if p.is_dir():
            require(rel in parents or rel.startswith(PLUGIN_PATH + '/assets/')
                    or rel.startswith(PLUGIN_PATH + '/skills/'),
                    'Unexpected release directory: {}'.format(rel))
        else:
            require(p.is_file(), 'Not a regular file: {}'.format(rel))
            require(rel == CHECKSUM_FILE or allowed_file(rel),
                    'Unexpected release file: {}'.format(rel))
            if rel != CHECKSUM_FILE:
                files[rel] = p
    return files


def validate(root):
    files = release_inventory(root)
    count = check_structure(root, files, release=True)
    check_integrity(root, files)
    return count, len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    args = parser.parse_args()
    try:
        skills, files = validate(args.root.resolve())
        print('PASS: slim release, {} Skill(s), {} file hashes.'.format(skills, files))
        print('Host discovery and runtime behavior still require a new chat and actual use.')
        return 0
    except (OSError, ValueError, AttributeError, TypeError) as error:
        print('FAIL: {}'.format(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
