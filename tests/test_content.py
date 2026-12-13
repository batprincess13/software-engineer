"""Additional dependency-free checks for safe governance behavior represented in source text.

These guardrails are *static*. They do not prove runtime model behavior.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8").lower()

class GovernanceContentTests(unittest.TestCase):
    def test_routing_workflow_is_registered(self):
        self.assertIn("workflows/project-onboarding.md", read("OPERATING_MANUAL.md"))
        self.assertIn("standards/applicability.md", read("workflows/project-onboarding.md"))

    def test_permission_and_evidence_boundaries(self):
        master = read("SKILL.md")
        self.assertIn("explicit-only", master)
        self.assertIn("within the user's authorization", master)
        self.assertIn("do not independently authorize destructive changes", master)
        self.assertIn("evidence", master)
        verify = read("workflows/completion-gate.md")
        for requirement in ("tests pass", "live service works", "unverified"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, verify)

    def test_sensitive_and_ai_risks_are_covered(self):
        security = read("standards/security-privacy.md")
        for requirement in ("authorization", "secret", "prompt injection", "least privilege"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, security)

    def test_debugging_and_traceability_are_real_modules(self):
        debug = read("workflows/root-cause-debugging.md")
        trace = read("workflows/requirements-traceability.md")
        for requirement in ("hypothes", "reproduce", "verify"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, debug)
        for requirement in ("orphan", "acceptance criteria", "read-only"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, trace)

    def test_source_access_failure_is_not_hidden(self):
        adapter = read("ADAPTERS.md")
        for requirement in ("local checkout", "public github", "failure", "same revision"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, adapter)

if __name__ == "__main__":
    unittest.main()
