"""Exercise naming, declared dependencies, invocation policy, and link validation in fixtures."""
import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

MODULE = importlib.util.spec_from_file_location(
    "suite_validation", Path(__file__).with_name("validate-suite.py"))
validation = importlib.util.module_from_spec(MODULE)
MODULE.loader.exec_module(validation)

FIXTURES = {
    "policy-writing": ("policy", False, ""),
    "consumer": ("procedure", False, "  applies: [policy-writing]\n"),
    "playbook-demo": ("playbook", True, "  uses: [consumer]\n"),
    "workflow": ("procedure", True, ""),
    "to-epic": ("procedure", True, ""),
    "build-a-loop": ("procedure", True, ""),
}


class SuiteValidationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        for name, (kind, implicit, extra) in FIXTURES.items():
            self.write(name, kind, implicit, extra)

    def write(self, name, kind, implicit, extra="", body="# Method\n"):
        folder = self.root / name
        (folder / "agents").mkdir(parents=True, exist_ok=True)
        (folder / "agents/openai.yaml").write_text(
            f"policy:\n  allow_implicit_invocation: {str(implicit).lower()}\n")
        (folder / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: Fixture.\nmetadata:\n  kind: {kind}\n{extra}---\n\n"
            f"{body}")

    def append(self, name, content):
        path = self.root / name / "SKILL.md"
        path.write_text(path.read_text() + content)

    def validate(self, retired=()):
        with contextlib.redirect_stdout(io.StringIO()):
            return validation.validate(self.root, retired)

    def test_valid_suite(self):
        self.assertEqual(self.validate(), set(FIXTURES))

    def test_own_reference_link(self):
        reference = self.root / "consumer/references/method.md"
        reference.parent.mkdir()
        reference.write_text("# Details\n")
        self.append("consumer", "\nRead [details](references/method.md).\n")
        self.assertEqual(self.validate(), set(FIXTURES))

    def test_prefix_must_match_kind(self):
        self.write("principle-wrong", "policy", False)
        with self.assertRaisesRegex(ValueError, "does not match the name prefix"):
            self.validate()

    def test_unknown_applies_name(self):
        self.write("other", "procedure", False, "  applies: [policy-missing]\n")
        with self.assertRaisesRegex(ValueError, "Unknown name"):
            self.validate()

    def test_applies_must_name_principle_or_policy(self):
        self.write("other", "procedure", False, "  applies: [consumer]\n")
        with self.assertRaisesRegex(ValueError, "lists a applies it cannot"):
            self.validate()

    def test_applies_may_not_name_a_procedure_owning_a_loop(self):
        self.write("other", "procedure", False, "  applies: [build-a-loop, policy-writing]\n")
        with self.assertRaisesRegex(ValueError, "lists a applies it cannot"):
            self.validate()

    def test_applies_may_not_name_itself(self):
        self.write("policy-writing", "policy", False, "  applies: [policy-writing]\n")
        with self.assertRaisesRegex(ValueError, "lists itself"):
            self.validate()

    def test_skill_name_convention_must_name_a_package(self):
        self.append("consumer", "\nApply skill:policy-writing, then skill:policy-missing.\n")
        with self.assertRaisesRegex(ValueError, "Unknown package .*skill:policy-missing"):
            self.validate()

    def test_skill_name_heading_link_must_resolve(self):
        self.append("build-a-loop", "\n## Rules\n")
        self.append("consumer", "\nFollow skill:build-a-loop#rules.\n")
        self.assertEqual(self.validate(), set(FIXTURES))
        self.append("consumer", "\nFollow skill:build-a-loop#missing-heading.\n")
        with self.assertRaisesRegex(ValueError, "Broken heading link .*skill:build-a-loop#missing-heading"):
            self.validate()

    def test_copied_terms_must_match_their_owner(self):
        self.append("to-epic", "\n## Terms\n\n- **Note:** an append-only entry.\n- **Other:** x.\n")
        self.append("build-a-loop", "\n## Terms\n\n- **Note:** an append-only entry.\n")
        self.assertEqual(self.validate(), set(FIXTURES))
        self.append("build-a-loop", "- **Other:** y.\n")
        with self.assertRaisesRegex(ValueError, "Term 'Other' in build-a-loop differs"):
            self.validate()

    def test_skill_name_convention_rejects_retired_names(self):
        self.append("consumer", "\nCompare candidates with skill:arena.\n")
        with self.assertRaisesRegex(ValueError, "retired package"):
            self.validate({"arena"})

    def test_only_playbooks_declare_uses(self):
        self.write("other", "procedure", False, "  uses: [consumer]\n")
        with self.assertRaisesRegex(ValueError, "Only playbooks declare"):
            self.validate()

    def test_playbook_uses_must_name_skills(self):
        self.write("playbook-bad", "playbook", True, "  uses: [policy-writing]\n")
        with self.assertRaisesRegex(ValueError, "lists a uses it cannot"):
            self.validate()

    def test_supporting_package_requires_explicit_false_policy(self):
        (self.root / "consumer/agents/openai.yaml").write_text("{}\n")
        with self.assertRaisesRegex(ValueError, "Invalid Codex implicit invocation policy"):
            self.validate()

    def test_router_and_playbooks_allow_implicit_invocation(self):
        for name in ("workflow", "to-epic", "build-a-loop", "playbook-demo"):
            with self.subTest(name=name):
                path = self.root / name / "agents/openai.yaml"
                path.write_text("policy:\n  allow_implicit_invocation: false\n")
                with self.assertRaisesRegex(ValueError, "Invalid Codex implicit invocation policy"):
                    self.validate()
                path.write_text("policy:\n  allow_implicit_invocation: true\n")

    def test_old_invocation_phrasing_is_rejected(self):
        self.append("consumer", "\nUse the `policy-writing` skill.\n")
        with self.assertRaisesRegex(ValueError, "Old 'Use the"):
            self.validate()

    def test_retired_reference_is_rejected(self):
        self.append("consumer", "\nCompare candidates with `arena`.\n")
        with self.assertRaisesRegex(ValueError, "retired package"):
            self.validate({"arena"})

    def test_harness_specific_call_is_rejected(self):
        self.append("consumer", '\nCall the Skill tool with "policy-writing".\n')
        with self.assertRaisesRegex(ValueError, "Harness-specific invocation"):
            self.validate()

    def test_cross_owner_reference_link(self):
        path = self.root / "policy-writing/references/internal.md"
        path.parent.mkdir()
        path.write_text("# Internal\n")
        self.append("consumer", "\nRead [it](../policy-writing/references/internal.md).\n")
        with self.assertRaisesRegex(ValueError, "Cross-skill file link"):
            self.validate()

    def test_raw_cross_owner_reference(self):
        self.append("consumer", "\nRead `/suite/policy-writing/references/internal.md`.\n")
        with self.assertRaisesRegex(ValueError, "Cross-skill raw file path"):
            self.validate()

    def test_installed_path_example_is_allowed(self):
        self.append("consumer", "\nRead /repo/.agents/skills/policy-writing/SKILL.md first.\n")
        self.assertEqual(self.validate(), set(FIXTURES))


if __name__ == "__main__":
    unittest.main()
