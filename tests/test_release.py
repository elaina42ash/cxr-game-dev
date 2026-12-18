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
# 独立列出应交付的名称，避免漏掉一项又误加另一项时数量仍相同。
SPECIALTY_TOPICS = {
    'game-level-design': 'references/level-design-and-production.md',
    'game-balance-design': 'references/numerical-design-and-validation.md',
    'game-narrative-design': 'references/narrative-design-and-validation.md',
    'game-ai-design': 'references/game-ai-design-and-validation.md',
    'game-character-art': 'references/character-art-production.md',
    'game-environment-art': 'references/scene-art-production.md',
    'unity-shader-rendering': 'references/shader-and-rendering.md',
    'game-animation-production': 'references/animation-production.md',
    'game-audio-design': 'references/audio-production.md',
    'unity-performance-optimization': 'references/performance-analysis.md',
    'game-production-management': 'references/production-planning-and-scope.md',
}
EXPECTED_SKILL_IDS = {
    *SPECIALTY_TOPICS,
    'game-design-mentor', 'game-engineering-mentor', 'unity-art-direction',
    'unity-character-feedback', 'unity-combat-feedback', 'unity-design-patterns',
    'unity-editor-ui-design', 'unity-game-presentation', 'unity-item-feedback',
    'unity-particle-effects', 'unity-project-guide', 'unity-testing',
    'unity-ui-asset-generation', 'unity-ui-feedback', 'unity-ui-navigation',
    'unity-world-feedback',
}
DESIGN_PATTERNS_PATH = Path('plugins/cxr-game-dev/skills/unity-design-patterns')
DESIGN_PATTERNS_RESOURCES = (
    'SKILL.md', 'agents/openai.yaml', 'references/pattern-selection.md',
    'references/unity-integration.md', 'references/review-and-adoption.md',
)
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

# 工程与演出的缺件用例聚焦其自有资料，正常打包用例仍逐文件比对整个插件。
ENGINEERING_PATH = Path('plugins/cxr-game-dev/skills/game-engineering-mentor')
ENGINEERING_TOPICS = ('references/engineering-review.md', 'references/engine-integration.md')
PRESENTATION_PATH = Path('plugins/cxr-game-dev/skills/unity-game-presentation')
PRESENTATION_TOPICS = ('references/presentation-design.md', 'references/sequence-and-lifecycle.md')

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
        skills = root / 'plugins/cxr-game-dev/skills'
        self.assertEqual({p.parent.name for p in skills.glob('*/SKILL.md')}, EXPECTED_SKILL_IDS)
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
        archive = self.output / 'cxr-game-dev-1.7.0.zip'
        # 同机重复构建可能稳定地产生不同于其他系统的顺序，另核对包内全路径。
        with zipfile.ZipFile(archive) as package:
            self.assertEqual(package.namelist(), sorted(package.namelist()))
        first = archive.read_bytes()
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

    def test_design_patterns_resource_omissions_prevent_release(self):
        """缺少设计模式整个目录或任一必需文件时，构建不得生成安装包。"""
        self._assert_omissions_prevent_release(DESIGN_PATTERNS_PATH, DESIGN_PATTERNS_RESOURCES)

    def test_ui_navigation_resource_omissions_prevent_release(self):
        self._assert_omissions_prevent_release(UI_NAVIGATION_PATH, UI_NAVIGATION_RESOURCES)

    def test_engineering_topic_omissions_prevent_release(self):
        """缺少工程导师或工程审查、接入资料时，构建不得留下安装包。"""
        self._assert_omissions_prevent_release(ENGINEERING_PATH, ENGINEERING_TOPICS)

    def test_presentation_topic_omissions_prevent_release(self):
        """缺少游戏演出、编排依据或生命周期资料时，构建不得留下安装包。"""
        self._assert_omissions_prevent_release(PRESENTATION_PATH, PRESENTATION_TOPICS)

    def _assert_omissions_prevent_release(self, skill_path, resources):
        """每次只移出测试副本中的一个目标，检查后恢复，隔离各个子用例。"""
        for index, resource in enumerate((None, *resources)):
            with self.subTest(resource=resource):
                target = self.root / skill_path
                if resource is not None:
                    target = target / resource
                target.resolve().relative_to(self.root.resolve())
                omitted = Path(self.temp.name) / f'omitted-{index}'
                case_output = self.output / f'missing-{skill_path.name}-{index}'
                target.rename(omitted)
                try:
                    result = self.build('--output-dir', str(case_output))
                    self._assert_missing_skill_error(result, skill_path.name, resource)
                    self.assertFalse(list(case_output.glob('*.zip')))
                finally:
                    omitted.rename(target)

    def test_rehashed_release_cannot_omit_design_patterns_or_resources(self):
        """重新生成摘要也不能让缺少设计模式文件的安装包通过结构校验。"""
        self._assert_rehashed_omissions_rejected(DESIGN_PATTERNS_PATH, DESIGN_PATTERNS_RESOURCES)

    def test_rehashed_release_cannot_omit_ui_navigation_or_resources(self):
        self._assert_rehashed_omissions_rejected(UI_NAVIGATION_PATH, UI_NAVIGATION_RESOURCES)

    def test_rehashed_release_cannot_omit_engineering_topics(self):
        """重算摘要后仍应识别工程导师或工程审查、接入资料缺失。"""
        self._assert_rehashed_omissions_rejected(ENGINEERING_PATH, ENGINEERING_TOPICS)

    def test_rehashed_release_cannot_omit_presentation_topics(self):
        """重算摘要后仍应识别游戏演出目录、编排或生命周期资料缺失。"""
        self._assert_rehashed_omissions_rejected(PRESENTATION_PATH, PRESENTATION_TOPICS)

    def _assert_rehashed_omissions_rejected(self, skill_path, resources, *, valid_root=None):
        """逐项从独立的解压副本移除目标，重算清单后检查包结构。"""
        # 同组专业共用一次解压结果，每次破坏只针对新的独立副本。
        if valid_root is None:
            valid_root = self.unpack()
        for index, resource in enumerate((None, *resources)):
            with self.subTest(resource=resource):
                root = Path(self.temp.name) / f'damaged-{skill_path.name}-{index}'
                shutil.copytree(valid_root, root)
                target = root / skill_path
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
                self._assert_missing_skill_error(result, skill_path.name, resource)

    def _assert_missing_skill_error(self, result, skill_id, resource):
        """区分缺少目录、读取主说明失败和缺少必需资源，排除无关失败。"""
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        if resource is None:
            self.assertIn(f'Missing required Skill: {skill_id}', result.stderr)
        elif resource == 'SKILL.md':
            self.assertIn(skill_id, result.stderr)
            self.assertIn(resource, result.stderr)
        else:
            self.assertIn(f'Missing Skill resource: {resource}', result.stderr)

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

    def test_specialty_omissions_prevent_release(self):
        """逐项省略每个专项入口的目录和交付文件，确认无法构建残缺的包。"""
        for skill_id, topic in SPECIALTY_TOPICS.items():
            with self.subTest(skill=skill_id):
                self._assert_omissions_prevent_release(
                    GAME_DESIGN_PATH.parent / skill_id, ('SKILL.md', 'agents/openai.yaml', topic))

    def test_rehashed_release_cannot_omit_specialties_or_resources(self):
        """重算摘要也不能掩盖新专业或其必备文件的缺失。"""
        valid_root = self.unpack()
        for skill_id, topic in SPECIALTY_TOPICS.items():
            with self.subTest(skill=skill_id):
                self._assert_rehashed_omissions_rejected(
                    GAME_DESIGN_PATH.parent / skill_id,
                    ('SKILL.md', 'agents/openai.yaml', topic), valid_root=valid_root)

    def test_specialty_topics_ship_with_their_own_entry(self):
        """每份专题在所有入口中只出现一次，且能从所属主说明直接打开。"""
        root = self.unpack()
        for skill_id, topic in SPECIALTY_TOPICS.items():
            with self.subTest(skill=skill_id):
                skill = root / GAME_DESIGN_PATH.parent / skill_id
                self.assertTrue((skill / topic).is_file())
                self.assertIn(f']({topic})', (skill / 'SKILL.md').read_text(encoding='utf-8'))
                # 直接比对独立预期，避免原目录留下副本或移入另一专业。
                self.assertEqual(list((root / GAME_DESIGN_PATH.parent).glob(f"*/{topic}")),
                                 [skill / topic])

    def test_game_design_resource_omissions_prevent_release(self):
        """逐一省略游戏设计交付文件，检查结构诊断和构建输出。"""
        self._assert_omissions_prevent_release(GAME_DESIGN_PATH, GAME_DESIGN_RESOURCES)

    def test_rehashed_release_cannot_omit_game_design_or_resources(self):
        """即使重算摘要，仍须准确指出缺失的游戏设计资料。"""
        self._assert_rehashed_omissions_rejected(GAME_DESIGN_PATH, GAME_DESIGN_RESOURCES)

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
        """逐一省略美术方向交付文件，检查结构诊断和构建输出。"""
        self._assert_omissions_prevent_release(ART_DIRECTION_PATH, ART_DIRECTION_RESOURCES)

    def test_rehashed_release_cannot_omit_art_direction_or_resources(self):
        """即使重算摘要，仍须准确指出缺失的美术方向资料。"""
        self._assert_rehashed_omissions_rejected(ART_DIRECTION_PATH, ART_DIRECTION_RESOURCES)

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
