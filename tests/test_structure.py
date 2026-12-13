"""Dependency-free structural checks for the SW_eng skill repository.

These checks validate files and internal references, not AI behavior.
Run: python -m unittest discover -s tests -v
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md", "SKILL.md", "OPERATING_MANUAL.md", "USER_INTERFACE.md", "ADAPTERS.md", "SOURCES.md",
    "standards/applicability.md",
    "standards/architecture-data.md",
    "standards/security-privacy.md",
    "standards/code-quality.md",
    "standards/testing-release.md",
    "workflows/project-onboarding.md",
    "workflows/verification.md",
    "templates/assessment.md",
    "workflows/requirements-traceability.md",
    "workflows/root-cause-debugging.md",
    "workflows/completion-gate.md",
    "tests/ADAPTATION_LOG.md",
    "tests/scenarios.md",
    "tests/TESTING.md",
]

class SkillStructureTests(unittest.TestCase):
    def test_required_files_exist_and_nonempty(self):
        for path in REQUIRED:
            with self.subTest(path=path):
                file = ROOT / path
                self.assertTrue(file.is_file(), f"Missing {path}")
                self.assertTrue(file.read_text(encoding="utf-8").strip(), f"Empty {path}")

    def test_skill_metadata_and_manual_activation(self):
        content = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        header = content.split("---", 2)[1]
        for key in ("name:", "description:", "version:", "activation: explicit-only"):
            with self.subTest(key=key):
                self.assertIn(key, header)
        self.assertIn("explicitly", content.lower())
        adapter = (ROOT / "ADAPTERS.md").read_text(encoding="utf-8").lower()
        self.assertIn("if retrieval fails", adapter)
        self.assertIn("stop short of claiming skill execution", adapter)
        self.assertIn("do not silently fall back", adapter)
        self.assertIn("OPERATING_MANUAL.md", content)
        self.assertIn("USER_INTERFACE.md", content)

    def test_module_map_references_resolve(self):
        controller = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        manual = (ROOT / "OPERATING_MANUAL.md").read_text(encoding="utf-8")
        for path in (
            "standards/applicability.md",
            "standards/architecture-data.md",
            "standards/security-privacy.md",
            "standards/code-quality.md",
            "standards/testing-release.md",
            "workflows/project-onboarding.md",
            "workflows/verification.md",
            "workflows/requirements-traceability.md",
            "workflows/root-cause-debugging.md",
            "workflows/completion-gate.md",
            "templates/assessment.md",
        ):
            with self.subTest(path=path):
                self.assertIn(path, manual)
                self.assertTrue((ROOT / path).is_file(), f"Unresolved reference: {path}")
        self.assertIn("Operating Manual", controller)
        self.assertIn("User Interface", controller)

    def test_changes_to_each_controller_trigger_push_validation(self):
        workflow = (ROOT / ".github/workflows/validate-skill.yml").read_text(encoding="utf-8")
        push_paths = workflow.split("    paths:\n", 1)[1].split("\n  pull_request:", 1)[0]
        for path in ("SKILL.md", "OPERATING_MANUAL.md", "USER_INTERFACE.md"):
            with self.subTest(path=path):
                self.assertIn(f"      - '{path}'", push_paths.splitlines())

    def test_verification_distinctions(self):
        verification = (ROOT / "workflows/verification.md").read_text(encoding="utf-8").lower()
        for phrase in ("unverified", "not applicable", "live verified", "deployed", "tested"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, verification)

    def test_no_local_markdown_links_point_outside_repository(self):
        for file in ROOT.rglob("*.md"):
            body = file.read_text(encoding="utf-8")
            for target in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", body):
                if target.startswith(("https://", "http://", "#", "mailto:")):
                    continue
                target = target.split("#", 1)[0]
                if not target:
                    continue
                with self.subTest(file=str(file.relative_to(ROOT)), link=target):
                    destination = (file.parent / target).resolve()
                    self.assertTrue(destination.is_relative_to(ROOT), "Link escapes repo")
                    self.assertTrue(destination.exists(), "Broken local markdown link")

if __name__ == "__main__":
    unittest.main()
