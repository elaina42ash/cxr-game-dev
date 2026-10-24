"""Exercise bundle acceptance/rejection through the public offline CLI."""

import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[1]
BASE_FILES = (
    ".agents/plugins/marketplace.json", ".gitattributes", ".gitignore",
    "README.md", "CODEX_HANDOFF.md", "VALIDATION.md", "validate_bundle.py",
    "plugins/cxr-game-dev/plugin.json",
    "plugins/cxr-game-dev/.codex-plugin/plugin.json",
    "plugins/cxr-game-dev/assets/composer-icon.svg",
    "plugins/cxr-game-dev/assets/logo.svg",
    "plugins/cxr-game-dev/skills/game-engineering-mentor/SKILL.md",
    "plugins/cxr-game-dev/skills/game-engineering-mentor/agents/openai.yaml",
    "plugins/cxr-game-dev/skills/game-engineering-mentor/references/engine-integration.md",
    "plugins/cxr-game-dev/skills/game-engineering-mentor/references/engineering-review.md",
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


class BundleValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="cxr-bundle-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in BASE_FILES:
            self.write(name, (SOURCE / name).read_bytes())
        for name, text in GUIDE_FILES.items():
            self.write(GUIDE + name, text.encode("utf-8"))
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

    def test_complete_two_skill_bundle_is_accepted(self):
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("2 Skill(s)", result.stdout)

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
        name = "plugins/cxr-game-dev/skills/game-engineering-mentor/agents/openai.yaml"
        (self.root / name).unlink()
        self.checksums()
        result = self.validate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("agents/openai.yaml", result.stderr)

    def test_local_serena_state_is_outside_bundle_integrity(self):
        self.write(".serena/project.local.yml", b"local_state: only\n")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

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
