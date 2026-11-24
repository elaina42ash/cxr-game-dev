"""Exercise the ZIP and validation CLIs against real plugin files."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

SOURCE = Path(__file__).resolve().parents[1]
GAME_DESIGN_PATH = Path('plugins/cxr-game-dev/skills/game-design-mentor')
GAME_DESIGN_RESOURCES = (
    'SKILL.md', 'agents/openai.yaml',
    'references/direction-and-concept.md', 'references/gameplay-and-player-experience.md',
    'references/systems-and-balance.md', 'references/content-and-player-journey.md',
    'references/theory-and-teaching.md', 'references/prototype-and-playtest.md',
    'references/design-documentation.md',
)
ART_DIRECTION_PATH = Path('plugins/cxr-game-dev/skills/unity-art-direction')
ART_DIRECTION_RESOURCES = (
    'SKILL.md', 'agents/openai.yaml',
    'references/direction-and-references.md', 'references/visual-language.md',
    'references/domain-planning.md', 'references/concept-previews.md',
    'references/theory-and-teaching.md', 'references/production-feasibility.md',
    'references/planning-documentation.md',
)


TESTING_PATH = Path('plugins/cxr-game-dev/skills/unity-testing')
TESTING_RESOURCES = (
    'SKILL.md', 'agents/openai.yaml', 'references/business-and-scenarios.md',
    'references/test-design-and-depth.md', 'references/business-execution.md',
    'references/environment-and-data.md', 'references/automation-and-evidence.md',
    'references/results-and-cleanup.md', 'references/theory-and-teaching.md',
)

PARTICLE_EFFECTS_PATH = Path('plugins/cxr-game-dev/skills/unity-particle-effects')
PARTICLE_EFFECTS_RESOURCES = (
    'SKILL.md', 'agents/openai.yaml', 'references/effect-design-and-style.md',
    'references/concept-previews.md', 'references/particle-system.md',
    'references/vfx-graph.md', 'references/ui-particles.md',
    'references/resources-and-production.md', 'references/delivery-and-validation.md',
)

UI_NAVIGATION_PATH = Path('plugins/cxr-game-dev/skills/unity-ui-navigation')
UI_NAVIGATION_RESOURCES = (
    'SKILL.md', 'agents/openai.yaml', 'references/information-architecture.md',
    'references/navigation-and-context.md', 'references/unity-integration-and-validation.md',
)


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'source'
        self.root.mkdir()
        for rel in ('.agents/plugins', 'plugins/cxr-game-dev', 'release'):
            shutil.copytree(SOURCE / rel, self.root / rel)
        # Keep fixture expectations independent of future production version bumps.
        for rel in ('plugin.json', '.codex-plugin/plugin.json'):
            p = self.root / 'plugins/cxr-game-dev' / rel
            data = json.loads(p.read_text(encoding='utf-8'))
            data['version'] = '1.7.0'
            p.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
        for name in ('build_release.py', 'validate_release.py', 'validate_bundle.py'):
            if (SOURCE / name).exists():
                shutil.copyfile(SOURCE / name, self.root / name)
        # Development-only material must neither be required nor copied.
        (self.root / 'tests').mkdir()
        (self.root / 'tests/large-example.png').write_bytes(b'fixture, not an asset')
        self.output = Path(self.temp.name) / 'output'

    def build(self, *args):
        return subprocess.run([sys.executable, str(self.root / 'build_release.py'),
                               '--root', str(self.root), '--output-dir', str(self.output),
                               *args], capture_output=True, text=True)

    def unpack(self):
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        archive = self.output / 'cxr-game-dev-1.7.0.zip'
        with zipfile.ZipFile(archive) as z:
            z.extractall(Path(self.temp.name) / 'unpacked')
        return Path(self.temp.name) / 'unpacked/cxr-game-dev-1.7.0'

    def validate(self, root):
        return subprocess.run([sys.executable, str(self.root / 'validate_release.py'),
                               '--root', str(root)], capture_output=True, text=True)

    def test_builds_installable_zip_without_development_material(self):
        root = self.unpack()
        self.assertEqual({p.name for p in root.iterdir()},
                         {'.agents', 'plugins', 'README.md', 'checksums.sha256'})
        expected = self.root / 'plugins/cxr-game-dev'
        for p in expected.rglob('*'):
            if p.is_file():
                self.assertEqual((root / 'plugins/cxr-game-dev' / p.relative_to(expected)).read_bytes(),
                                 p.read_bytes())
        self.assertEqual(len(list((root / 'plugins/cxr-game-dev/skills').glob('*/SKILL.md'))), 15)
        result = self.validate(root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('1.7.0', (root / 'README.md').read_text(encoding='utf-8'))

    def test_release_checksums_cover_exactly_the_shipped_files(self):
        root = self.unpack()
        entries = [line.split('  ', 1) for line in (root / 'checksums.sha256').read_text().splitlines()]
        actual = {p.relative_to(root).as_posix() for p in root.rglob('*')
                  if p.is_file() and p.name != 'checksums.sha256'}
        self.assertEqual({rel for _, rel in entries}, actual)
        for sha, rel in entries:
            self.assertEqual(hashlib.sha256((root / rel).read_bytes()).hexdigest(), sha)

    def test_same_source_produces_identical_zip_bytes(self):
        self.assertEqual(self.build().returncode, 0)
        first = (self.output / 'cxr-game-dev-1.7.0.zip').read_bytes()
        self.assertEqual(self.build('--output-dir', str(self.output / 'second')).returncode, 0)
        self.assertEqual((self.output / 'second/cxr-game-dev-1.7.0.zip').read_bytes(), first)

    def test_existing_archive_is_not_overwritten(self):
        self.output.mkdir()
        archive = self.output / 'cxr-game-dev-1.7.0.zip'
        archive.write_bytes(b'keep existing release')
        self.assertNotEqual(self.build().returncode, 0)
        self.assertEqual(archive.read_bytes(), b'keep existing release')

    def test_missing_skill_reference_prevents_release(self):
        (self.root / 'plugins/cxr-game-dev/skills/unity-project-guide/references/unity-evidence.md').unlink()
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('unity-evidence.md', result.stderr)
        self.assertFalse(list(self.output.glob('*.zip')))

    def test_tag_version_must_match_manifest(self):
        result = self.build('--expected-version', '9.9.9')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Tag version does not match', result.stderr)
        self.assertFalse(list(self.output.glob('*.zip')))

    def test_ui_navigation_resource_omissions_prevent_release(self):
        for index, resource in enumerate(UI_NAVIGATION_RESOURCES):
            with self.subTest(resource=resource):
                path = self.root / UI_NAVIGATION_PATH / resource
                original = path.read_bytes()
                case_output = self.output / f'missing-navigation-{index}'
                path.unlink()
                try:
                    result = self.build('--output-dir', str(case_output))
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertIn(resource, result.stderr)
                    self.assertFalse(list(case_output.glob('*.zip')))
                finally:
                    path.write_bytes(original)

    def test_rehashed_release_cannot_omit_ui_navigation_or_resources(self):
        valid_root = self.unpack()
        for index, resource in enumerate((None, *UI_NAVIGATION_RESOURCES)):
            with self.subTest(resource=resource):
                root = Path(self.temp.name) / f'damaged-navigation-{index}'
                shutil.copytree(valid_root, root)
                target = root / UI_NAVIGATION_PATH
                if resource is not None:
                    target = target / resource
                target.resolve().relative_to(root.resolve())
                if resource is None:
                    shutil.rmtree(target)
                else:
                    target.unlink()
                entries = []
                for path in sorted(root.rglob('*')):
                    if path.is_file() and path.name != 'checksums.sha256':
                        entries.append('{}  {}\n'.format(
                            hashlib.sha256(path.read_bytes()).hexdigest(),
                            path.relative_to(root).as_posix(),
                        ))
                (root / 'checksums.sha256').write_text(''.join(entries), encoding='utf-8', newline='\n')
                result = self.validate(root)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                if resource is None:
                    self.assertIn('Missing required Skill: unity-ui-navigation', result.stderr)
                else:
                    self.assertIn(resource, result.stderr)

    def test_particle_effects_resource_omissions_prevent_release(self):
        for index, resource in enumerate(PARTICLE_EFFECTS_RESOURCES):
            with self.subTest(resource=resource):
                path = self.root / PARTICLE_EFFECTS_PATH / resource
                original = path.read_bytes()
                case_output = self.output / f'missing-particle-{index}'
                path.unlink()
                try:
                    result = self.build('--output-dir', str(case_output))
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertIn(resource, result.stderr)
                    self.assertFalse(list(case_output.glob('*.zip')))
                finally:
                    path.write_bytes(original)

    def test_rehashed_release_cannot_omit_particle_effects_or_resources(self):
        valid_root = self.unpack()
        for index, resource in enumerate((None, *PARTICLE_EFFECTS_RESOURCES)):
            with self.subTest(resource=resource):
                root = Path(self.temp.name) / f'damaged-particle-{index}'
                shutil.copytree(valid_root, root)
                target = root / PARTICLE_EFFECTS_PATH
                if resource is not None:
                    target = target / resource
                target.resolve().relative_to(root.resolve())
                if resource is None:
                    shutil.rmtree(target)
                else:
                    target.unlink()
                entries = []
                for path in sorted(root.rglob('*')):
                    if path.is_file() and path.name != 'checksums.sha256':
                        entries.append('{}  {}\n'.format(
                            hashlib.sha256(path.read_bytes()).hexdigest(),
                            path.relative_to(root).as_posix(),
                        ))
                (root / 'checksums.sha256').write_text(
                    ''.join(entries), encoding='utf-8', newline='\n'
                )
                result = self.validate(root)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn(resource or 'unity-particle-effects', result.stderr)

    def test_game_design_resource_omissions_prevent_release(self):
        for index, resource in enumerate(GAME_DESIGN_RESOURCES):
            with self.subTest(resource=resource):
                path = self.root / GAME_DESIGN_PATH / resource
                original = path.read_bytes()
                case_output = self.output / 'missing-{}'.format(index)
                path.unlink()
                try:
                    result = self.build('--output-dir', str(case_output))
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertIn(resource, result.stderr)
                    self.assertFalse(list(case_output.glob('*.zip')))
                finally:
                    path.write_bytes(original)

    def test_rehashed_release_cannot_omit_game_design_or_resources(self):
        valid_root = self.unpack()
        for index, resource in enumerate((None, *GAME_DESIGN_RESOURCES)):
            with self.subTest(resource=resource):
                root = Path(self.temp.name) / 'damaged-{}'.format(index)
                shutil.copytree(valid_root, root)
                target = root / GAME_DESIGN_PATH
                if resource is not None:
                    target = target / resource
                target.resolve().relative_to(root.resolve())
                if resource is None:
                    shutil.rmtree(target)
                else:
                    target.unlink()
                entries = []
                for path in sorted(root.rglob('*')):
                    if path.is_file() and path.name != 'checksums.sha256':
                        entries.append('{}  {}\n'.format(
                            hashlib.sha256(path.read_bytes()).hexdigest(),
                            path.relative_to(root).as_posix(),
                        ))
                (root / 'checksums.sha256').write_text(
                    ''.join(entries), encoding='utf-8', newline='\n'
                )
                result = self.validate(root)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn(resource or 'game-design-mentor', result.stderr)

    def test_testing_resource_omissions_prevent_release(self):
        for index, resource in enumerate(TESTING_RESOURCES):
            with self.subTest(resource=resource):
                path = self.root / TESTING_PATH / resource
                original = path.read_bytes()
                case_output = self.output / 'missing-testing-{}'.format(index)
                path.unlink()
                try:
                    result = self.build('--output-dir', str(case_output))
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertIn(resource, result.stderr)
                    self.assertFalse(list(case_output.glob('*.zip')))
                finally:
                    path.write_bytes(original)

    def test_rehashed_release_cannot_omit_testing_or_resources(self):
        valid_root = self.unpack()
        for index, resource in enumerate((None, *TESTING_RESOURCES)):
            with self.subTest(resource=resource):
                root = Path(self.temp.name) / 'damaged-testing-{}'.format(index)
                shutil.copytree(valid_root, root)
                target = root / TESTING_PATH
                if resource is not None:
                    target = target / resource
                target.resolve().relative_to(root.resolve())
                if resource is None:
                    shutil.rmtree(target)
                else:
                    target.unlink()
                entries = []
                for path in sorted(root.rglob('*')):
                    if path.is_file() and path.name != 'checksums.sha256':
                        entries.append('{}  {}\n'.format(
                            hashlib.sha256(path.read_bytes()).hexdigest(),
                            path.relative_to(root).as_posix(),
                        ))
                (root / 'checksums.sha256').write_text(
                    ''.join(entries), encoding='utf-8', newline='\n'
                )
                result = self.validate(root)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn(resource or 'unity-testing', result.stderr)

    def test_art_direction_resource_omissions_prevent_release(self):
        for index, resource in enumerate(ART_DIRECTION_RESOURCES):
            with self.subTest(resource=resource):
                path = self.root / ART_DIRECTION_PATH / resource
                original = path.read_bytes()
                case_output = self.output / 'missing-art-{}'.format(index)
                path.unlink()
                try:
                    result = self.build('--output-dir', str(case_output))
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertIn(resource, result.stderr)
                    self.assertFalse(list(case_output.glob('*.zip')))
                finally:
                    path.write_bytes(original)

    def test_rehashed_release_cannot_omit_art_direction_or_resources(self):
        valid_root = self.unpack()
        for index, resource in enumerate((None, *ART_DIRECTION_RESOURCES)):
            with self.subTest(resource=resource):
                root = Path(self.temp.name) / 'damaged-art-{}'.format(index)
                shutil.copytree(valid_root, root)
                target = root / ART_DIRECTION_PATH
                if resource is not None:
                    target = target / resource
                target.resolve().relative_to(root.resolve())
                if resource is None:
                    shutil.rmtree(target)
                else:
                    target.unlink()
                entries = []
                for path in sorted(root.rglob('*')):
                    if path.is_file() and path.name != 'checksums.sha256':
                        entries.append('{}  {}\n'.format(
                            hashlib.sha256(path.read_bytes()).hexdigest(),
                            path.relative_to(root).as_posix(),
                        ))
                (root / 'checksums.sha256').write_text(
                    ''.join(entries), encoding='utf-8', newline='\n'
                )
                result = self.validate(root)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn(resource or 'unity-art-direction', result.stderr)

    def test_tampered_release_is_rejected(self):
        root = self.unpack()
        (root / 'README.md').write_text('tampered', encoding='utf-8')
        result = self.validate(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('SHA-256 mismatch', result.stderr)

    def test_extra_development_content_is_rejected_even_with_updated_checksums(self):
        root = self.unpack()
        p = root / 'tests/example.txt'
        p.parent.mkdir()
        p.write_bytes(b'extra')
        with (root / 'checksums.sha256').open('a') as f:
            f.write(hashlib.sha256(b'extra').hexdigest() + '  tests/example.txt\n')
        self.assertNotEqual(self.validate(root).returncode, 0)

    def test_plugin_version_disagreement_prevents_release(self):
        p = self.root / 'plugins/cxr-game-dev/.codex-plugin/plugin.json'
        data = json.loads(p.read_text(encoding='utf-8'))
        data['version'] = '9.9.9'
        p.write_text(json.dumps(data), encoding='utf-8')
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('manifests disagree', result.stderr)

    def test_marketplace_path_must_resolve_inside_the_package(self):
        p = self.root / '.agents/plugins/marketplace.json'
        data = json.loads(p.read_text(encoding='utf-8'))
        data['plugins'][0]['source']['path'] = '../outside-plugin'
        p.write_text(json.dumps(data), encoding='utf-8')
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Unsafe relative path', result.stderr)
        self.assertFalse(list(self.output.glob('*.zip')))

    def test_hidden_git_directory_is_not_ignored_in_an_install_package(self):
        root = self.unpack()
        (root / '.git').mkdir()
        result = self.validate(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Unexpected release directory', result.stderr)


if __name__ == '__main__':
    unittest.main()
