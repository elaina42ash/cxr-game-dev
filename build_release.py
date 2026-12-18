#!/usr/bin/env python3
"""Build a deterministic slim ZIP using Python's standard library only."""
import argparse
from pathlib import Path
import sys
import tempfile
import zipfile

from validate_bundle import (CHECKSUM_FILE, PLUGIN, check_structure, digest,
                             inventory, read_json, require)
from validate_release import PLUGIN_PATH, allowed_file, release_inventory, validate


def build(root, output, expected_version=None):
    plugin_root = root / PLUGIN_PATH
    manifest = read_json(plugin_root / 'plugin.json')
    version = manifest.get('version')
    # Validate before using the version in any filesystem path.
    plugin_files = inventory(plugin_root)
    files = {PLUGIN_PATH + '/' + rel: path for rel, path in plugin_files.items()}
    marketplace = root / '.agents/plugins/marketplace.json'
    template = root / 'release/README.md'
    for p in (root / '.agents', marketplace.parent, marketplace,
              plugin_root, plugin_root.parent, root / 'release', template):
        require(not p.is_symlink(), 'Symlink is not allowed: {}'.format(p))
    require(marketplace.is_file(), 'Missing marketplace catalog')
    require(template.is_file(), 'Missing release README template')
    files['.agents/plugins/marketplace.json'] = marketplace
    files['README.md'] = template
    check_structure(root, files, release=True)
    require(expected_version is None or version == expected_version,
            'Tag version does not match plugin version: {} != {}'.format(expected_version, version))
    for rel in files:
        require(allowed_file(rel), 'Unexpected plugin payload: {}'.format(rel))
    name = '{}-{}'.format(PLUGIN, version)
    output.mkdir(parents=True, exist_ok=True)
    archive = output / (name + '.zip')
    require(not archive.exists(), 'Archive already exists: {}'.format(archive))

    with tempfile.TemporaryDirectory(prefix='cxr-release-') as temporary:
        stage = Path(temporary) / name
        for rel, source in sorted(files.items()):
            destination = stage / rel
            destination.parent.mkdir(parents=True, exist_ok=True)
            if rel == 'README.md':
                text = source.read_text(encoding='utf-8')
                require('@VERSION@' in text, 'Release README template must contain @VERSION@')
                destination.write_bytes(text.replace('@VERSION@', version).encode('utf-8'))
            else:
                destination.write_bytes(source.read_bytes())
        shipped = release_inventory(stage)
        checksums = ''.join('{}  {}\n'.format(digest(p), rel) for rel, p in sorted(shipped.items()))
        (stage / CHECKSUM_FILE).write_bytes(checksums.encode('utf-8'))
        validate(stage)
        # Exclusive create protects an existing artifact; delete only our partial file on failure.
        with archive.open('xb') as stream:
            try:
                with zipfile.ZipFile(stream, 'w', compression=zipfile.ZIP_DEFLATED,
                                     compresslevel=9) as package:
                    # 按包内路径的实际字符排序，避免本机文件系统的大小写规则改变归档顺序。
                    for p in sorted(stage.rglob('*'), key=lambda path: path.relative_to(stage).as_posix()):
                        if p.is_file():
                            info = zipfile.ZipInfo(name + '/' + p.relative_to(stage).as_posix(),
                                                   date_time=(1980, 1, 1, 0, 0, 0))
                            info.create_system = 3
                            info.external_attr = 0o100644 << 16
                            info.compress_type = zipfile.ZIP_DEFLATED
                            package.writestr(info, p.read_bytes(), compresslevel=9)
            except BaseException:
                stream.close()
                archive.unlink()
                raise
    return archive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--output-dir', type=Path)
    parser.add_argument('--expected-version', help='Optional tag version without the leading v')
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        result = build(root, args.output_dir.resolve() if args.output_dir else root / 'dist',
                       args.expected_version)
        print('PASS: {}'.format(result))
        return 0
    except (OSError, ValueError, AttributeError, TypeError, zipfile.BadZipFile) as error:
        print('FAIL: {}'.format(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
