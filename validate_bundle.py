#!/usr/bin/env python3
"""Read-only, offline checks for this bundle; not a full plugin/YAML schema validator."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import unquote, urlsplit


PLUGIN = "cxr-game-dev"
SKILL = "game-engineering-mentor"
# 源码和精简包共用必备文件清单。即使正文链接和文件摘要一同更新，也要能发现缺失的专题。
REQUIRED_SKILL_FILES = {
    SKILL: (
        "agents/openai.yaml", "references/engine-integration.md",
        "references/engineering-review.md",
    ),
    "unity-design-patterns": (
        "SKILL.md", "agents/openai.yaml", "references/pattern-selection.md",
        "references/unity-integration.md", "references/review-and-adoption.md",
    ),
    "unity-project-guide": ("agents/openai.yaml", "references/unity-evidence.md", "references/explaining-runtime.md"),
    "unity-ui-feedback": ("agents/openai.yaml", "references/feedback-design.md",
                          "references/interaction-lifecycle.md", "references/unity-integration.md",
                          "references/review-and-validation.md"),
    "unity-ui-navigation": (
        "SKILL.md", "agents/openai.yaml", "references/information-architecture.md",
        "references/navigation-and-context.md", "references/unity-integration-and-validation.md",
    ),
    "unity-character-feedback": ("agents/openai.yaml", "references/feedback-design.md",
                                 "references/interaction-lifecycle.md", "references/unity-integration.md",
                                 "references/review-and-validation.md"),
    "unity-combat-feedback": ("agents/openai.yaml", "references/feedback-design.md",
                              "references/interaction-lifecycle.md", "references/unity-integration.md",
                              "references/review-and-validation.md"),
    "unity-item-feedback": ("agents/openai.yaml", "references/feedback-design.md",
                            "references/interaction-lifecycle.md", "references/unity-integration.md",
                            "references/review-and-validation.md"),
    "unity-world-feedback": ("agents/openai.yaml", "references/feedback-design.md",
                             "references/interaction-lifecycle.md", "references/unity-integration.md",
                             "references/review-and-validation.md"),
    "unity-game-presentation": (
        "agents/openai.yaml", "references/presentation-design.md",
        "references/sequence-and-lifecycle.md", "references/unity-integration.md",
        "references/review-and-preview.md", "references/types/combat.md",
        "references/types/narrative.md", "references/types/entrances-and-reveals.md",
        "references/types/world.md", "references/types/rewards-and-results.md",
    ),
    "unity-ui-asset-generation": (
        "agents/openai.yaml", "references/requirements-and-style.md",
        "references/asset-specifications.md", "references/generation-and-iteration.md",
        "references/delivery-and-validation.md", "references/modes/match-existing-style.md",
        "references/modes/design-new-ui.md",
    ),
    "unity-editor-ui-design": (
        "agents/openai.yaml", "references/planner-centered-design.md",
        "references/visual-agreement.md", "references/unity-editor-integration.md",
        "references/reliable-editing.md", "references/review-and-validation.md",
    ),
    "game-design-mentor": (
        "SKILL.md", "agents/openai.yaml", "references/direction-and-concept.md",
        "references/gameplay-and-player-experience.md", "references/systems-and-balance.md",
        "references/content-and-player-journey.md", "references/theory-and-teaching.md",
        "references/prototype-and-playtest.md", "references/design-documentation.md",
    ),
    # 专项入口各自携带原文。按实际归属检查，其他目录的同名资料不能替代本地文件。
    "game-level-design": (
        "SKILL.md", "agents/openai.yaml", "references/level-design-and-production.md",
    ),
    "game-balance-design": (
        "SKILL.md", "agents/openai.yaml", "references/numerical-design-and-validation.md",
    ),
    "game-narrative-design": (
        "SKILL.md", "agents/openai.yaml", "references/narrative-design-and-validation.md",
    ),
    "game-ai-design": (
        "SKILL.md", "agents/openai.yaml", "references/game-ai-design-and-validation.md",
    ),
    "game-character-art": (
        "SKILL.md", "agents/openai.yaml", "references/character-art-production.md",
    ),
    "game-environment-art": (
        "SKILL.md", "agents/openai.yaml", "references/scene-art-production.md",
    ),
    "unity-shader-rendering": (
        "SKILL.md", "agents/openai.yaml", "references/shader-and-rendering.md",
    ),
    "game-animation-production": (
        "SKILL.md", "agents/openai.yaml", "references/animation-production.md",
    ),
    "game-audio-design": (
        "SKILL.md", "agents/openai.yaml", "references/audio-production.md",
    ),
    "unity-performance-optimization": (
        "SKILL.md", "agents/openai.yaml", "references/performance-analysis.md",
    ),
    "game-production-management": (
        "SKILL.md", "agents/openai.yaml", "references/production-planning-and-scope.md",
    ),
    "unity-art-direction": (
        "SKILL.md", "agents/openai.yaml", "references/direction-and-references.md",
        "references/visual-language.md", "references/domain-planning.md",
        "references/concept-previews.md", "references/theory-and-teaching.md",
        "references/production-feasibility.md", "references/planning-documentation.md",
    ),
    "unity-testing": (
        "SKILL.md", "agents/openai.yaml", "references/business-and-scenarios.md",
        "references/test-design-and-depth.md", "references/business-execution.md",
        "references/environment-and-data.md", "references/automation-and-evidence.md",
        "references/results-and-cleanup.md", "references/theory-and-teaching.md",
    ),
    "unity-particle-effects": (
        "SKILL.md", "agents/openai.yaml", "references/effect-design-and-style.md",
        "references/concept-previews.md", "references/particle-system.md",
        "references/vfx-graph.md", "references/ui-particles.md",
        "references/resources-and-production.md", "references/delivery-and-validation.md",
    ),
}
EXCLUDED_DIRS = {".git", "__pycache__"}
CHECKSUM_FILE = "checksums.sha256"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inside(path, root):
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        raise ValueError("Path escapes its allowed root: {}".format(path))
    return path


def relative_path(value):
    require(isinstance(value, str) and value, "Expected a non-empty relative path")
    path = PurePosixPath(value)
    require(not path.is_absolute() and ".." not in path.parts and "\\" not in value,
            "Unsafe relative path: {}".format(value))
    require(not re.match(r"^[A-Za-z]:", value), "Drive-qualified path is not portable")
    return path


def inventory(root):
    found = {}
    for directory, dirs, files in os.walk(str(root), followlinks=False):
        directory = Path(directory)
        for name in dirs + files:
            require(not (directory / name).is_symlink(),
                    "Symlink is not allowed: {}".format(directory / name))
        dirs[:] = sorted(name for name in dirs if name not in EXCLUDED_DIRS
                         and not (directory == root and name in {".serena", "dist"}))
        for name in sorted(files):
            if directory == root and name == ".git":
                continue  # A linked worktree stores root Git metadata in a file.
            path = directory / name
            require(path.is_file(), "Not a regular file: {}".format(path))
            key = path.relative_to(root).as_posix()
            require("\n" not in key and "\r" not in key and "\\" not in key,
                    "Filename is unsuitable for the integrity manifest: {}".format(key))
            if key != CHECKSUM_FILE:
                found[key] = path
    return dict(sorted(found.items()))


def read_json(path):
    result = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(result, dict), "Expected a JSON object: {}".format(path))
    return result


def scalar(text, key, label):
    # Deliberately supports this bundle's single-line YAML strings, not full YAML.
    matches = re.findall(r"^\s*" + re.escape(key) + r":\s*(.*?)\s*$", text, re.MULTILINE)
    require(len(matches) == 1, "Expected one {} in {}".format(key, label))
    value = matches[0]
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    require(value and value not in ("|", ">", "|-", ">-", "null", "~"),
            "Expected a non-empty, single-line {} in {}".format(key, label))
    return value


def check_links(skill_dir, plugin_root):
    for markdown in skill_dir.rglob("*.md"):
        text = markdown.read_text(encoding="utf-8")
        for destination in re.findall(r"\]\(<?([^\s)>]+)>?(?:\s+[^)]*)?\)", text):
            parsed = urlsplit(destination)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            local = unquote(parsed.path)
            require(not local.startswith("/") and "\\" not in local,
                    "Non-portable local Markdown link in {}: {}".format(markdown, destination))
            target = inside(markdown.parent / local, plugin_root)
            require(target.exists(), "Missing local Markdown target in {}: {}".format(markdown, destination))


def check_structure(root, files, *, release=False):
    required = ("README.md",) if release else (
        "README.md", "CODEX_HANDOFF.md", "VALIDATION.md", "validate_bundle.py")
    for filename in required:
        require(filename in files, "Missing bundle file: {}".format(filename))
    plugin_root = root / "plugins" / PLUGIN
    portable = read_json(plugin_root / "plugin.json")
    compatibility = read_json(plugin_root / ".codex-plugin" / "plugin.json")
    require(portable.get("$schema") == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
            "Unexpected portable plugin schema identifier")
    require(portable.get("name") == PLUGIN, "Unexpected portable plugin name")
    require(re.fullmatch(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?",
                         str(portable.get("version", ""))) is not None,
            "Plugin version must be a semantic version")
    for field in ("name", "version", "description", "author"):
        require(portable.get(field) and portable.get(field) == compatibility.get(field),
                "Plugin manifests disagree on, or omit: {}".format(field))
    extension = portable.get("extensions", {}).get("com.openai", {})
    interface = extension.get("interface", {})
    require(isinstance(interface, dict) and interface.get("displayName") and interface.get("shortDescription"),
            "Portable OpenAI interface metadata is incomplete")
    require(interface == compatibility.get("interface"), "Plugin interface metadata differs")
    for field in ("displayName", "shortDescription", "longDescription", "developerName", "category"):
        require(isinstance(interface.get(field), str) and interface[field].strip(),
                "Missing interface field: {}".format(field))
    require(isinstance(interface.get("capabilities"), list), "Interface capabilities must be a list")
    for field in ("logo", "composerIcon"):
        asset = interface.get(field)
        safe_asset = relative_path(asset)
        require(asset.startswith("./"), "Asset paths must start with ./: {}".format(field))
        target = inside(plugin_root.joinpath(*safe_asset.parts), plugin_root)
        require(target.is_file(), "Missing plugin asset: {}".format(asset))
    require(compatibility.get("skills") == "./skills/", "Compatibility skills path must be ./skills/")

    marketplace = read_json(root / ".agents" / "plugins" / "marketplace.json")
    require(marketplace.get("name") == "cxr-personal", "Unexpected marketplace name")
    entries = marketplace.get("plugins", [])
    require(isinstance(entries, list) and all(isinstance(item, dict) for item in entries),
            "Marketplace plugins must be a list of objects")
    matches = [item for item in entries if item.get("name") == PLUGIN]
    require(len(matches) == 1, "Marketplace must contain exactly one entry for {}".format(PLUGIN))
    policy = matches[0].get("policy", {})
    require(policy.get("installation") == "AVAILABLE", "Unexpected installation policy")
    require(policy.get("authentication") == "ON_INSTALL", "Unexpected authentication policy")
    require(matches[0].get("category") == interface["category"], "Marketplace category differs")
    source = matches[0].get("source", {})
    require(isinstance(source, dict) and source.get("source") == "local", "Expected a local plugin source")
    source_path = source.get("path")
    safe_source = relative_path(source_path)
    require(source_path == "./plugins/" + PLUGIN, "Unexpected marketplace source path")
    resolved_source = inside(root.joinpath(*safe_source.parts), root)
    require(resolved_source.resolve() == plugin_root.resolve(), "Marketplace resolves to a different plugin")

    skill_root = plugin_root / "skills"
    require(skill_root.is_dir(), "Missing skills directory")
    skill_dirs = sorted(path for path in skill_root.iterdir()
                        if path.is_dir() and path.name not in EXCLUDED_DIRS)
    for required_name in REQUIRED_SKILL_FILES:
        require(any(path.name == required_name for path in skill_dirs),
                "Missing required Skill: {}".format(required_name))
    for skill_dir in skill_dirs:
        name = skill_dir.name
        require(len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name),
                "Invalid skill directory name: {}".format(name))
        text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        frontmatter = re.match(r"\A---[ \t]*\n(.*?)\n---(?:[ \t]*\n|$)", text, re.DOTALL)
        require(frontmatter is not None, "Missing YAML frontmatter: {}".format(name))
        metadata = frontmatter.group(1)
        require(scalar(metadata, "name", name) == name, "Skill name and directory differ: {}".format(name))
        require(len(scalar(metadata, "description", name)) <= 1024, "Skill description exceeds 1024 characters")
        ui_path = skill_dir / "agents" / "openai.yaml"
        for required in REQUIRED_SKILL_FILES.get(name, ()):
            require((skill_dir / required).is_file(), "Missing Skill resource: {}".format(required))
        if ui_path.is_file():
            ui = ui_path.read_text(encoding="utf-8")
            scalar(ui, "display_name", str(ui_path))
            scalar(ui, "short_description", str(ui_path))
            require("$" + name in scalar(ui, "default_prompt", str(ui_path)),
                    "Default prompt must mention ${}".format(name))
        check_links(skill_dir, plugin_root)
    return len(skill_dirs)


def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def check_integrity(root, files):
    expected = {}
    for number, line in enumerate((root / CHECKSUM_FILE).read_text(encoding="utf-8").splitlines(), 1):
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        require(match is not None, "Invalid checksum entry at line {}".format(number))
        sha, filename = match.groups()
        relative_path(filename)
        require(filename not in expected, "Duplicate checksum entry: {}".format(filename))
        expected[filename] = sha
    missing = sorted(set(expected) - set(files))
    extra = sorted(set(files) - set(expected))
    require(not missing and not extra,
            "File inventory differs; missing={}, unlisted={}".format(missing, extra))
    for filename, path in files.items():
        require(digest(path) == expected[filename], "SHA-256 mismatch: {}".format(filename))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--print-checksums", action="store_true",
                        help="Print a fresh manifest after structure checks; do not verify the old manifest")
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        require(root.is_dir(), "Bundle root is not a directory: {}".format(root))
        files = inventory(root)
        skill_count = check_structure(root, files)
        if args.print_checksums:
            for filename, path in files.items():
                print("{}  {}".format(digest(path), filename))
        else:
            check_integrity(root, files)
            print("PASS: bundle structure, {} Skill(s), and {} file hashes.".format(skill_count, len(files)))
            print("This does not verify host installation, discovery, runtime behavior, or the full official schema.")
        return 0
    except (OSError, ValueError, AttributeError, TypeError) as error:
        print("FAIL: {}".format(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
