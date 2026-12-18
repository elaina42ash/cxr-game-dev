"""Exercise bundle acceptance/rejection through the public offline CLI."""

import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[1]
# 测试独立列出交付文件，避免校验器漏列资料时测试副本也跟着遗漏。
ENGINEERING_SKILL = "game-engineering-mentor"
ENGINEERING_RESOURCES = (
    "SKILL.md", "agents/openai.yaml", "references/engine-integration.md",
    "references/engineering-review.md",
)
DESIGN_PATTERNS_SKILL = "unity-design-patterns"
DESIGN_PATTERNS_RESOURCES = (
    "SKILL.md", "agents/openai.yaml", "references/pattern-selection.md",
    "references/unity-integration.md", "references/review-and-adoption.md",
)
SPECIALTY_TOPICS = {
    "game-level-design": "references/level-design-and-production.md",
    "game-balance-design": "references/numerical-design-and-validation.md",
    "game-narrative-design": "references/narrative-design-and-validation.md",
    "game-ai-design": "references/game-ai-design-and-validation.md",
    "game-character-art": "references/character-art-production.md",
    "game-environment-art": "references/scene-art-production.md",
    "unity-shader-rendering": "references/shader-and-rendering.md",
    "game-animation-production": "references/animation-production.md",
    "game-audio-design": "references/audio-production.md",
    "unity-performance-optimization": "references/performance-analysis.md",
    "game-production-management": "references/production-planning-and-scope.md",
}
BASE_FILES = (
    ".agents/plugins/marketplace.json", ".gitattributes", ".gitignore",
    "README.md", "CODEX_HANDOFF.md", "VALIDATION.md", "validate_bundle.py",
    "plugins/cxr-game-dev/plugin.json",
    "plugins/cxr-game-dev/.codex-plugin/plugin.json",
    "plugins/cxr-game-dev/assets/composer-icon.svg",
    "plugins/cxr-game-dev/assets/logo.svg",
    *(f"plugins/cxr-game-dev/skills/{ENGINEERING_SKILL}/{resource}"
      for resource in ENGINEERING_RESOURCES),
    *(f"plugins/cxr-game-dev/skills/{DESIGN_PATTERNS_SKILL}/{resource}"
      for resource in DESIGN_PATTERNS_RESOURCES),
    *(f"plugins/cxr-game-dev/skills/{skill_id}/{resource}"
      for skill_id, topic in SPECIALTY_TOPICS.items()
      for resource in ("SKILL.md", "agents/openai.yaml", topic)),
)
GUIDE = "plugins/cxr-game-dev/skills/unity-project-guide/"
GUIDE_FILES = {
    "SKILL.md": (
        "---\nname: unity-project-guide\n"
        "description: Use when explaining a Unity project's runtime flow.\n---\n"
        "Read [evidence](references/unity-evidence.md) and "
        "[explanation](references/explaining-runtime.md).\n"
    ),
    "agents/openai.yaml": (
        'interface:\n  display_name: "Unity Project Guide"\n'
        '  short_description: "Explain the runtime flow of an existing Unity project"\n'
        '  default_prompt: "Use $unity-project-guide to explain this project."\n'
    ),
    "references/unity-evidence.md": "# Evidence\nRead the project's actual sources.\n",
    "references/explaining-runtime.md": "# Explanation\nStart with an overall runtime flow.\n",
}
FEEDBACK = "plugins/cxr-game-dev/skills/unity-ui-feedback/"
FEEDBACK_REFERENCES = (
    "references/feedback-design.md", "references/interaction-lifecycle.md",
    "references/unity-integration.md", "references/review-and-validation.md",
)
FEEDBACK_FILES = {
    "SKILL.md": (
        "---\nname: unity-ui-feedback\n"
        "description: Use when working on Unity UI interaction feedback.\n---\n"
        "Use the project's actual UI implementation.\n"
    ),
    "agents/openai.yaml": (
        'interface:\n  display_name: "Unity UI Feedback"\n'
        '  short_description: "Design interaction feedback for the current Unity UI"\n'
        '  default_prompt: "Use $unity-ui-feedback for this interface."\n'
    ),
    **{name: "# Reference\nFollow the current task and actual evidence.\n"
       for name in FEEDBACK_REFERENCES},
}
GAMEPLAY_SKILLS = (
    "unity-character-feedback", "unity-combat-feedback",
    "unity-item-feedback", "unity-world-feedback",
)
GAMEPLAY_REFERENCES = (
    "references/feedback-design.md", "references/interaction-lifecycle.md",
    "references/unity-integration.md", "references/review-and-validation.md",
)
PRESENTATION_SKILL = "unity-game-presentation"
PRESENTATION_REFERENCES = (
    "references/presentation-design.md", "references/sequence-and-lifecycle.md",
    "references/unity-integration.md", "references/review-and-preview.md",
    "references/types/combat.md", "references/types/narrative.md",
    "references/types/entrances-and-reveals.md", "references/types/world.md",
    "references/types/rewards-and-results.md",
)


UI_ASSET_SKILL = "unity-ui-asset-generation"
UI_ASSET_REFERENCES = (
    "references/requirements-and-style.md", "references/asset-specifications.md",
    "references/generation-and-iteration.md", "references/delivery-and-validation.md",
    "references/modes/match-existing-style.md", "references/modes/design-new-ui.md",
)

EDITOR_UI_SKILL = "unity-editor-ui-design"
EDITOR_UI_REFERENCES = (
    "references/planner-centered-design.md", "references/visual-agreement.md",
    "references/unity-editor-integration.md", "references/reliable-editing.md",
    "references/review-and-validation.md",
)

GAME_DESIGN_SKILL = "game-design-mentor"
GAME_DESIGN_REFERENCES = (
    "references/direction-and-concept.md", "references/gameplay-and-player-experience.md",
    "references/systems-and-balance.md", "references/content-and-player-journey.md",
    "references/theory-and-teaching.md", "references/prototype-and-playtest.md",
    "references/design-documentation.md",
)

ART_DIRECTION_SKILL = "unity-art-direction"
ART_DIRECTION_REFERENCES = (
    "references/direction-and-references.md", "references/visual-language.md",
    "references/domain-planning.md", "references/concept-previews.md",
    "references/theory-and-teaching.md", "references/production-feasibility.md",
    "references/planning-documentation.md",
)


def gameplay_files(skill_id):
    prefix = "plugins/cxr-game-dev/skills/{}/".format(skill_id)
    files = {
        "SKILL.md": (
            "---\nname: {}\n".format(skill_id)
            + "description: Use when working on relevant Unity gameplay feedback.\n---\n"
            + "Use actual project evidence and the current functional goal.\n"
        ),
        "agents/openai.yaml": (
            'interface:\n  display_name: "{}"\n'.format(skill_id)
            + '  short_description: "Review feedback in the current Unity gameplay task"\n'
            + '  default_prompt: "Use ${} for a basic feedback check."\n'.format(skill_id)
        ),
        **{name: "# Reference\nUse the relevant domain and actual evidence.\n"
           for name in GAMEPLAY_REFERENCES},
    }
    return {prefix + name: text for name, text in files.items()}


def presentation_files():
    prefix = "plugins/cxr-game-dev/skills/{}/".format(PRESENTATION_SKILL)
    files = {
        "SKILL.md": (
            "---\nname: {}\n".format(PRESENTATION_SKILL)
            + "description: Use when designing or reviewing Unity game presentations.\n---\n"
            + "Use actual presentation goals, capabilities and evidence.\n"
        ),
        "agents/openai.yaml": (
            'interface:\n  display_name: "Unity Game Presentation"\n'
            '  short_description: "Design complete Unity presentations and stage timing"\n'
            '  default_prompt: "Use $unity-game-presentation for a basic presentation check."\n'
        ),
        **{name: "# Reference\nUse actual presentation and ownership contracts.\n"
           for name in PRESENTATION_REFERENCES},
    }
    return {prefix + name: text for name, text in files.items()}


def ui_asset_files() -> dict[str, str]:
    prefix = "plugins/cxr-game-dev/skills/{}/".format(UI_ASSET_SKILL)
    files = {
        "SKILL.md": (
            "---\nname: {}\n".format(UI_ASSET_SKILL)
            + "description: Use when explicitly requesting Unity UI image assets.\n---\n"
            + "Use the current material task and actual image evidence.\n"
        ),
        "agents/openai.yaml": (
            'interface:\n  display_name: "Unity UI Asset Generation"\n'
            '  short_description: "Design and generate usable Unity UI image assets"\n'
            '  default_prompt: "Use $unity-ui-asset-generation to create UI assets."\n'
        ),
        **{name: "# Reference\nUse actual requirements, references and delivered files.\n"
           for name in UI_ASSET_REFERENCES},
    }
    return {prefix + name: text for name, text in files.items()}


def editor_ui_files() -> dict[str, str]:
    prefix = "plugins/cxr-game-dev/skills/{}/".format(EDITOR_UI_SKILL)
    files = {
        "SKILL.md": (
            "---\nname: {}\n".format(EDITOR_UI_SKILL)
            + "description: Use when working on Unity Editor interfaces.\n---\n"
            + "Use the current tool task and actual editor evidence.\n"
        ),
        "agents/openai.yaml": (
            'interface:\n  display_name: "Unity Editor UI Design"\n'
            + '  short_description: "Design usable Unity Editor windows and Inspectors"\n'
            + '  default_prompt: "Use $unity-editor-ui-design for this editor tool."\n'
        ),
        **{name: "# Reference\nUse actual workflow, design agreement and editing contracts.\n"
           for name in EDITOR_UI_REFERENCES},
    }
    return {prefix + name: text for name, text in files.items()}


def game_design_files() -> dict[str, str]:
    prefix = "plugins/cxr-game-dev/skills/{}/".format(GAME_DESIGN_SKILL)
    files = {
        "SKILL.md": (
            "---\nname: {}\n".format(GAME_DESIGN_SKILL)
            + "description: Use when explicitly requesting game design guidance.\n---\n"
            + "Use the current design goal and actual evidence.\n"
        ),
        "agents/openai.yaml": (
            'interface:\n  display_name: "Game Design Mentor"\n'
            '  short_description: "Explore game concepts and teach applied design theory"\n'
            '  default_prompt: "Use $game-design-mentor for this game design task."\n'
        ),
        **{name: "# Reference\nUse actual design choices, assumptions and evidence.\n"
           for name in GAME_DESIGN_REFERENCES},
    }
    return {prefix + name: text for name, text in files.items()}


def art_direction_files() -> dict[str, str]:
    prefix = "plugins/cxr-game-dev/skills/{}/".format(ART_DIRECTION_SKILL)
    files = {
        "SKILL.md": (
            "---\nname: {}\n".format(ART_DIRECTION_SKILL)
            + "description: Use when planning a Unity game's visual direction.\n---\n"
            + "Use the current planning choices and actual visual evidence.\n"
        ),
        "agents/openai.yaml": (
            'interface:\n  display_name: "Unity Art Direction"\n'
            '  short_description: "Plan Unity game visuals with applied art teaching"\n'
            '  default_prompt: "Use $unity-art-direction for this visual planning task."\n'
        ),
        **{name: "# Reference\nUse actual visual evidence and current choices.\n"
           for name in ART_DIRECTION_REFERENCES},
    }
    return {prefix + name: text for name, text in files.items()}

TESTING_SKILL = "unity-testing"
TESTING_REFERENCES = (
    "references/business-and-scenarios.md", "references/test-design-and-depth.md",
    "references/business-execution.md", "references/environment-and-data.md",
    "references/automation-and-evidence.md", "references/results-and-cleanup.md",
    "references/theory-and-teaching.md",
)

def testing_files() -> dict[str, str]:
    prefix = "plugins/cxr-game-dev/skills/{}/".format(TESTING_SKILL)
    files = {
        "SKILL.md": (
            "---\nname: {}\n".format(TESTING_SKILL)
            + "description: Use when the user explicitly requests Unity testing.\n---\n"
            + "Use the current testing choices and actual business evidence.\n"
        ),
        "agents/openai.yaml": (
            'interface:\n  display_name: "Unity Testing"\n'
            '  short_description: "Design and execute Unity business tests with evidence"\n'
            '  default_prompt: "Use $unity-testing for this business testing task."\n'
        ),
        **{name: "# Reference\nUse actual business evidence and current choices.\n"
           for name in TESTING_REFERENCES},
    }
    return {prefix + name: text for name, text in files.items()}


PARTICLE_EFFECTS_SKILL = "unity-particle-effects"
PARTICLE_EFFECTS_REFERENCES = (
    "references/effect-design-and-style.md", "references/concept-previews.md",
    "references/particle-system.md", "references/vfx-graph.md",
    "references/ui-particles.md", "references/resources-and-production.md",
    "references/delivery-and-validation.md",
)


def particle_effects_files() -> dict[str, str]:
    prefix = f"plugins/cxr-game-dev/skills/{PARTICLE_EFFECTS_SKILL}/"
    files = {
        "SKILL.md": (
            f"---\nname: {PARTICLE_EFFECTS_SKILL}\n"
            "description: Use when the user requests Unity particle effects.\n---\n"
            "Confirm the particle effect proposal before authoring.\n"
        ),
        "agents/openai.yaml": (
            'interface:\n  display_name: "Unity Particle Effects"\n'
            '  short_description: "Design and create Unity particle effects"\n'
            '  default_prompt: "Use $unity-particle-effects for this effect."\n'
        ),
        **{name: "# Reference\nConfirm the current effect proposal.\n"
           for name in PARTICLE_EFFECTS_REFERENCES},
    }
    return {prefix + name: text for name, text in files.items()}


UI_NAVIGATION_SKILL = "unity-ui-navigation"
UI_NAVIGATION_REFERENCES = (
    "references/information-architecture.md",
    "references/navigation-and-context.md",
    "references/unity-integration-and-validation.md",
)


def ui_navigation_files() -> dict[str, str]:
    prefix = f"plugins/cxr-game-dev/skills/{UI_NAVIGATION_SKILL}/"
    # The required-file contract must hold even when the main file has no links.
    files = {
        "SKILL.md": (
            f"---\nname: {UI_NAVIGATION_SKILL}\n"
            "description: Use when organizing Unity runtime UI and navigation.\n---\n"
            "Give a concise proposal based on the current feature.\n"
        ),
        "agents/openai.yaml": (
            'interface:\n  display_name: "Unity UI Navigation"\n'
            '  short_description: "Organize Unity runtime UI and navigation"\n'
            '  default_prompt: "Use $unity-ui-navigation for this screen."\n'
        ),
        **{name: "# Reference\nTrace the actual path for the current feature.\n"
           for name in UI_NAVIGATION_REFERENCES},
    }
    return {prefix + name: text for name, text in files.items()}


class BundleValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="cxr-bundle-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in BASE_FILES:
            self.write(name, (SOURCE / name).read_bytes())
        for name, text in GUIDE_FILES.items():
            self.write(GUIDE + name, text.encode("utf-8"))
        for name, text in FEEDBACK_FILES.items():
            self.write(FEEDBACK + name, text.encode("utf-8"))
        for skill_id in GAMEPLAY_SKILLS:
            for name, text in gameplay_files(skill_id).items():
                self.write(name, text.encode("utf-8"))
        for name, text in presentation_files().items():
            self.write(name, text.encode("utf-8"))
        for name, text in ui_asset_files().items():
            self.write(name, text.encode("utf-8"))
        for name, text in editor_ui_files().items():
            self.write(name, text.encode("utf-8"))
        for name, text in game_design_files().items():
            self.write(name, text.encode("utf-8"))
        for name, text in art_direction_files().items():
            self.write(name, text.encode("utf-8"))
        for name, text in testing_files().items():
            self.write(name, text.encode("utf-8"))
        for name, text in particle_effects_files().items():
            self.write(name, text.encode("utf-8"))
        for name, text in ui_navigation_files().items():
            self.write(name, text.encode("utf-8"))
        self.checksums()

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def checksums(self):
        lines = []
        for path in sorted(self.root.rglob("*")):
            if path.is_file() and path.name != "checksums.sha256":
                lines.append("{}  {}\n".format(
                    hashlib.sha256(path.read_bytes()).hexdigest(),
                    path.relative_to(self.root).as_posix(),
                ))
        (self.root / "checksums.sha256").write_text(
            "".join(lines), encoding="utf-8", newline="\n"
        )

    def validate(self):
        return subprocess.run(
            [sys.executable, "-X", "utf8", str(SOURCE / "validate_bundle.py"),
             "--root", str(self.root)],
            capture_output=True, text=True, encoding="utf-8", timeout=15,
        )

    def test_complete_twenty_skill_bundle_is_accepted(self):
        """完整测试副本包含原有十六项和四项可独立选择的专业。"""
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("27 Skill(s)", result.stdout)

    def test_delivered_design_patterns_cannot_be_omitted(self):
        """即使工程导师不再链接专项说明，完整源码包仍须包含设计模式。"""
        self._assert_skill_required(DESIGN_PATTERNS_SKILL)

    def test_delivered_ui_navigation_cannot_be_omitted(self):
        self._assert_skill_required(UI_NAVIGATION_SKILL)

    def _assert_skill_required(self, skill_id):
        """把整个专项临时移出测试包，重算摘要后检查缺少目录的诊断。"""
        directory = self.root / "plugins/cxr-game-dev/skills" / skill_id
        directory.resolve().relative_to(self.root.resolve())
        with tempfile.TemporaryDirectory() as omitted:
            moved = Path(omitted) / skill_id
            directory.rename(moved)
            try:
                self.checksums()
                result = self.validate()
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn(f"Missing required Skill: {skill_id}", result.stderr)
            finally:
                # 下一个专业必须在完整副本上单独验证。
                moved.rename(directory)
                self.checksums()

    def test_delivered_design_patterns_requires_each_declared_file(self):
        """检查设计模式的主说明、显示配置和三份专项参考。"""
        self._assert_resources_required(DESIGN_PATTERNS_SKILL, DESIGN_PATTERNS_RESOURCES)

    def test_delivered_ui_navigation_requires_each_declared_file(self):
        resources = ("SKILL.md", "agents/openai.yaml", *UI_NAVIGATION_REFERENCES)
        self._assert_resources_required(UI_NAVIGATION_SKILL, resources)

    def _assert_resources_required(self, skill_id, resources):
        """逐项检查必需文件，避免把链接或摘要错误当成资源检查结果。"""
        for resource in resources:
            name = f"plugins/cxr-game-dev/skills/{skill_id}/{resource}"
            with self.subTest(resource=resource):
                path = self.root / name
                original = path.read_bytes()
                path.unlink()
                try:
                    self.checksums()
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    if resource == "SKILL.md":
                        self.assertIn(skill_id, result.stderr)
                        self.assertIn(resource, result.stderr)
                    else:
                        self.assertIn(f"Missing Skill resource: {resource}", result.stderr)
                finally:
                    self.write(name, original)
                    self.checksums()

    def test_delivered_particle_effects_cannot_be_omitted(self):
        directory = self.root / "plugins/cxr-game-dev/skills" / PARTICLE_EFFECTS_SKILL
        directory.resolve().relative_to(self.root.resolve())
        for name in particle_effects_files():
            (self.root / name).unlink()
        for path in sorted(directory.rglob("*"), reverse=True):
            if path.is_dir():
                path.rmdir()
        directory.rmdir()
        self.checksums()
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(PARTICLE_EFFECTS_SKILL, result.stderr)

    def test_delivered_particle_effects_requires_each_declared_file(self):
        prefix = f"plugins/cxr-game-dev/skills/{PARTICLE_EFFECTS_SKILL}/"
        for name in particle_effects_files():
            with self.subTest(resource=name):
                path = self.root / name
                original = path.read_bytes()
                path.unlink()
                self.checksums()
                try:
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertIn(name.removeprefix(prefix), result.stderr)
                finally:
                    self.write(name, original)
                    self.checksums()

    def test_delivered_testing_cannot_be_omitted(self):
        files = testing_files()
        directory = self.root / "plugins/cxr-game-dev/skills" / TESTING_SKILL
        directory.resolve().relative_to(self.root.resolve())
        for name in files:
            (self.root / name).unlink()
        for path in sorted(directory.rglob("*"), reverse=True):
            if path.is_dir():
                path.rmdir()
        directory.rmdir()
        self.checksums()
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(TESTING_SKILL, result.stderr)

    def test_delivered_testing_requires_each_declared_file(self):
        prefix = "plugins/cxr-game-dev/skills/{}/".format(TESTING_SKILL)
        for name in testing_files():
            with self.subTest(resource=name):
                path = self.root / name
                original = path.read_bytes()
                path.unlink()
                self.checksums()
                try:
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertIn(name.removeprefix(prefix), result.stderr)
                finally:
                    self.write(name, original)
                    self.checksums()

    def test_delivered_art_direction_cannot_be_omitted(self):
        files = art_direction_files()
        directory = self.root / "plugins/cxr-game-dev/skills" / ART_DIRECTION_SKILL
        directory.resolve().relative_to(self.root.resolve())
        for name in files:
            (self.root / name).unlink()
        for path in sorted(directory.rglob("*"), reverse=True):
            if path.is_dir():
                path.rmdir()
        directory.rmdir()
        self.checksums()
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(ART_DIRECTION_SKILL, result.stderr)

    def test_delivered_art_direction_requires_each_declared_file(self):
        """逐项检查美术方向的主说明、显示配置与视觉规划资料。"""
        resources = ("SKILL.md", "agents/openai.yaml", *ART_DIRECTION_REFERENCES)
        self._assert_resources_required(ART_DIRECTION_SKILL, resources)

    def test_delivered_game_design_cannot_be_omitted(self):
        files = game_design_files()
        directory = self.root / "plugins/cxr-game-dev/skills" / GAME_DESIGN_SKILL
        directory.resolve().relative_to(self.root.resolve())
        for name in files:
            (self.root / name).unlink()
        for path in sorted(directory.rglob("*"), reverse=True):
            if path.is_dir():
                path.rmdir()
        directory.rmdir()
        self.checksums()
        try:
            result = self.validate()
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn(GAME_DESIGN_SKILL, result.stderr)
        finally:
            for name, text in files.items():
                self.write(name, text.encode("utf-8"))
            self.checksums()

    def test_specialties_require_directory_and_local_resources(self):
        """每项独立检查目录、主说明、显示配置和本地专题的缺失诊断。"""
        for skill_id, topic in SPECIALTY_TOPICS.items():
            with self.subTest(skill=skill_id):
                self._assert_skill_required(skill_id)
                self._assert_resources_required(skill_id, ("SKILL.md", "agents/openai.yaml", topic))

    def test_delivered_game_design_requires_each_declared_file(self):
        """检查游戏设计全部交付文件，包括没有正文链接的测试副本中的专项资料。"""
        resources = ("SKILL.md", "agents/openai.yaml", *GAME_DESIGN_REFERENCES)
        self._assert_resources_required(GAME_DESIGN_SKILL, resources)

    def test_delivered_editor_ui_cannot_be_omitted(self):
        files = editor_ui_files()
        directory = self.root / "plugins/cxr-game-dev/skills" / EDITOR_UI_SKILL
        directory.resolve().relative_to(self.root.resolve())
        for name in files:
            (self.root / name).unlink()
        for path in sorted(directory.rglob("*"), reverse=True):
            if path.is_dir():
                path.rmdir()
        directory.rmdir()
        self.checksums()
        try:
            result = self.validate()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(EDITOR_UI_SKILL, result.stderr)
        finally:
            for name, text in files.items():
                self.write(name, text.encode("utf-8"))
            self.checksums()

    def test_delivered_editor_ui_requires_ui_metadata(self):
        path = self.root / "plugins/cxr-game-dev/skills" / EDITOR_UI_SKILL / "agents/openai.yaml"
        original = path.read_bytes()
        path.unlink()
        self.checksums()
        try:
            result = self.validate()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("agents/openai.yaml", result.stderr)
        finally:
            path.write_bytes(original)
            self.checksums()

    def test_delivered_editor_ui_requires_each_reference(self):
        for name in EDITOR_UI_REFERENCES:
            with self.subTest(resource=name):
                path = self.root / "plugins/cxr-game-dev/skills" / EDITOR_UI_SKILL / name
                original = path.read_bytes()
                path.unlink()
                self.checksums()
                try:
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(name, result.stderr)
                finally:
                    path.write_bytes(original)
                    self.checksums()

    def test_delivered_ui_asset_generation_cannot_be_omitted(self):
        files = ui_asset_files()
        directory = self.root / "plugins/cxr-game-dev/skills" / UI_ASSET_SKILL
        directory.resolve().relative_to(self.root.resolve())
        for name in files:
            (self.root / name).unlink()
        for path in sorted(directory.rglob("*"), reverse=True):
            if path.is_dir():
                path.rmdir()
        directory.rmdir()
        self.checksums()
        try:
            result = self.validate()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(UI_ASSET_SKILL, result.stderr)
        finally:
            for name, text in files.items():
                self.write(name, text.encode("utf-8"))
            self.checksums()

    def test_delivered_ui_asset_generation_requires_ui_metadata(self):
        path = self.root / "plugins/cxr-game-dev/skills" / UI_ASSET_SKILL / "agents/openai.yaml"
        original = path.read_bytes()
        path.unlink()
        self.checksums()
        try:
            result = self.validate()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("agents/openai.yaml", result.stderr)
        finally:
            path.write_bytes(original)
            self.checksums()

    def test_delivered_ui_asset_generation_requires_each_reference(self):
        for name in UI_ASSET_REFERENCES:
            with self.subTest(resource=name):
                path = self.root / "plugins/cxr-game-dev/skills" / UI_ASSET_SKILL / name
                original = path.read_bytes()
                path.unlink()
                self.checksums()
                try:
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(name, result.stderr)
                finally:
                    path.write_bytes(original)
                    self.checksums()

    def test_delivered_game_presentation_cannot_be_omitted(self):
        files = presentation_files()
        directory = self.root / "plugins/cxr-game-dev/skills" / PRESENTATION_SKILL
        directory.resolve().relative_to(self.root.resolve())
        for name in files:
            (self.root / name).unlink()
        for path in sorted(directory.rglob("*"), reverse=True):
            if path.is_dir():
                path.rmdir()
        directory.rmdir()
        self.checksums()
        try:
            result = self.validate()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(PRESENTATION_SKILL, result.stderr)
        finally:
            for name, text in files.items():
                self.write(name, text.encode("utf-8"))
            self.checksums()

    def test_delivered_game_presentation_requires_ui_metadata(self):
        path = self.root / "plugins/cxr-game-dev/skills" / PRESENTATION_SKILL / "agents/openai.yaml"
        original = path.read_bytes()
        path.unlink()
        self.checksums()
        try:
            result = self.validate()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("agents/openai.yaml", result.stderr)
        finally:
            path.write_bytes(original)
            self.checksums()

    def test_delivered_game_presentation_requires_each_reference(self):
        """演出类型、编排和生命周期资料缺失时，错误须指明对应的必备文件。"""
        self._assert_resources_required(PRESENTATION_SKILL, PRESENTATION_REFERENCES)

    def test_delivered_gameplay_skill_cannot_be_omitted(self):
        for skill_id in GAMEPLAY_SKILLS:
            with self.subTest(skill=skill_id):
                files = gameplay_files(skill_id)
                directory = self.root / "plugins/cxr-game-dev/skills" / skill_id
                for name in files:
                    (self.root / name).unlink()
                for path in sorted(directory.rglob("*"), reverse=True):
                    if path.is_dir():
                        path.rmdir()
                directory.rmdir()
                self.checksums()
                try:
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(skill_id, result.stderr)
                finally:
                    for name, text in files.items():
                        self.write(name, text.encode("utf-8"))
                    self.checksums()

    def test_delivered_gameplay_requires_ui_metadata(self):
        for skill_id in GAMEPLAY_SKILLS:
            with self.subTest(skill=skill_id):
                name = "plugins/cxr-game-dev/skills/{}/agents/openai.yaml".format(skill_id)
                path = self.root / name
                original = path.read_bytes()
                path.unlink()
                self.checksums()
                try:
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("agents/openai.yaml", result.stderr)
                finally:
                    path.write_bytes(original)
                    self.checksums()

    def test_delivered_gameplay_requires_each_reference(self):
        for skill_id in GAMEPLAY_SKILLS:
            for name in GAMEPLAY_REFERENCES:
                with self.subTest(skill=skill_id, resource=name):
                    path = self.root / "plugins/cxr-game-dev/skills" / skill_id / name
                    original = path.read_bytes()
                    path.unlink()
                    self.checksums()
                    try:
                        result = self.validate()
                        self.assertNotEqual(result.returncode, 0)
                        self.assertIn(name, result.stderr)
                    finally:
                        path.write_bytes(original)
                        self.checksums()

    def test_delivered_ui_feedback_cannot_be_omitted(self):
        for name in FEEDBACK_FILES:
            (self.root / (FEEDBACK + name)).unlink()
        for path in sorted((self.root / FEEDBACK).rglob("*"), reverse=True):
            if path.is_dir():
                path.rmdir()
        (self.root / FEEDBACK).rmdir()
        self.checksums()
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unity-ui-feedback", result.stderr)

    def test_delivered_feedback_requires_ui_metadata(self):
        (self.root / (FEEDBACK + "agents/openai.yaml")).unlink()
        self.checksums()
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("agents/openai.yaml", result.stderr)

    def test_delivered_feedback_requires_each_reference(self):
        for name in FEEDBACK_REFERENCES:
            with self.subTest(resource=name):
                path = self.root / (FEEDBACK + name)
                original = path.read_bytes()
                path.unlink()
                self.checksums()
                result = self.validate()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(name, result.stderr)
                path.write_bytes(original)
                self.checksums()

    def test_delivered_unity_guide_cannot_be_omitted(self):
        for name in GUIDE_FILES:
            (self.root / (GUIDE + name)).unlink()
        # Empty directories contribute no integrity entries.
        for path in sorted((self.root / GUIDE).rglob("*"), reverse=True):
            if path.is_dir():
                path.rmdir()
        (self.root / GUIDE).rmdir()
        self.checksums()
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unity-project-guide", result.stderr)

    def test_delivered_guide_requires_ui_metadata(self):
        (self.root / (GUIDE + "agents/openai.yaml")).unlink()
        self.checksums()
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("agents/openai.yaml", result.stderr)

    def test_missing_guide_reference_is_rejected(self):
        (self.root / (GUIDE + "references/unity-evidence.md")).unlink()
        self.checksums()
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unity-evidence.md", result.stderr)

    def test_original_mentor_resources_remain_required(self):
        """使用真实工程导师资料，区分必备文件缺失和正文断链。"""
        self._assert_resources_required(ENGINEERING_SKILL, ENGINEERING_RESOURCES)

    def test_local_serena_state_is_outside_bundle_integrity(self):
        self.write(".serena/project.local.yml", b"local_state: only\n")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_worktree_git_file_is_outside_bundle_integrity(self):
        self.write(".git", b"gitdir: ../git/worktrees/test\n")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_root_dist_output_is_outside_development_integrity(self):
        self.write("dist/cxr-game-dev.zip", b"generated archive\n")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_nested_dist_remains_part_of_plugin_integrity(self):
        self.write(GUIDE + "dist/unlisted.txt", b"not a root build artifact\n")
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unlisted", result.stderr)

    def test_nested_git_file_cannot_hide_unlisted_content(self):
        self.write(FEEDBACK + ".git", b"unexpected plugin content\n")
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unlisted", result.stderr)

    def test_unlisted_deliverable_is_still_rejected(self):
        self.write(GUIDE + "references/unlisted.md", b"unlisted deliverable\n")
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unlisted", result.stderr)

    def test_nested_plugin_serena_folder_cannot_hide_unlisted_content(self):
        self.write(GUIDE + ".serena/hidden.txt", b"unexpected plugin content\n")
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("hidden.txt", result.stderr)

    def test_changed_content_cannot_be_hidden_by_new_structure(self):
        with (self.root / "README.md").open("ab") as stream:
            stream.write(b"\nintentional integrity fault\n")
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SHA-256 mismatch: README.md", result.stderr)


if __name__ == "__main__":
    unittest.main()
