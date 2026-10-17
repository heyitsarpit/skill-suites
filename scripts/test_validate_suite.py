"""Exercise ownership boundaries and named invocation validation in isolated fixtures."""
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


class InvocationValidationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        for name in ("writing", "consumer"):
            folder = self.root / name
            (folder / "agents").mkdir(parents=True)
            (folder / "agents/openai.yaml").write_text(
                "policy:\n  allow_implicit_invocation: false\n")
            body = '# Method\n'
            if name != "writing":
                body += 'Use the `writing` skill before drafting or revising prose.\n'
            (folder / "SKILL.md").write_text(
                f'---\nname: {name}\ndescription: Fixture method.\n'
                f'metadata:\n  kind: procedure\n---\n\n{body}')

    def append(self, name, content):
        path = self.root / name / "SKILL.md"
        path.write_text(path.read_text() + content)

    def validate(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return validation.validate(self.root)

    def test_default_invocation_and_own_reference(self):
        reference = self.root / "consumer/references/method.md"
        reference.parent.mkdir()
        reference.write_text('# Details\n')
        self.append("consumer", '\nRead [details](references/method.md).\n')
        self.assertEqual(self.validate(), {"writing", "consumer"})

    def test_named_dependency_allows_codex_implicit_policy(self):
        (self.root / "writing/agents/openai.yaml").write_text(
            'policy:\n  allow_implicit_invocation: false\n')
        self.assertEqual(self.validate(), {"writing", "consumer"})

    def test_supporting_skill_requires_explicit_false_policy(self):
        path = self.root / "consumer/agents/openai.yaml"
        for content in ("{}\n", "policy:\n  allow_implicit_invocation: true\n"):
            with self.subTest(content=content):
                path.write_text(content)
                with self.assertRaisesRegex(ValueError, "Invalid Codex implicit invocation policy"):
                    self.validate()

    def test_workflow_keeps_automatic_selection(self):
        folder = self.root / "workflow"
        (folder / "agents").mkdir(parents=True)
        (folder / "SKILL.md").write_text(
            "---\nname: workflow\ndescription: Fixture mode.\n"
            "metadata:\n  kind: procedure\n---\n\n# Workflow\n")
        policy = folder / "agents/openai.yaml"
        policy.write_text("{}\n")
        self.assertEqual(self.validate(), {"writing", "consumer", "workflow"})
        policy.write_text("policy:\n  allow_implicit_invocation: false\n")
        with self.assertRaisesRegex(ValueError, "Invalid Codex implicit invocation policy"):
            self.validate()

    def test_unknown_registered_name(self):
        self.append("consumer", '\nUse the `missing` skill.\n')
        with self.assertRaisesRegex(ValueError, "Unknown invoked skill"):
            self.validate()

    def test_user_only_skill_cannot_be_called_internally(self):
        path = self.root / "writing/SKILL.md"
        path.write_text(path.read_text().replace(
            'metadata:', 'disable-model-invocation: true\nmetadata:'))
        (path.parent / "agents/openai.yaml").write_text(
            'policy:\n  allow_implicit_invocation: false\n')
        with self.assertRaisesRegex(ValueError, "Internally called skill"):
            self.validate()

    def test_harness_specific_call_is_rejected(self):
        self.append("consumer", '\nCall the Skill tool with "writing".\n')
        with self.assertRaisesRegex(ValueError, "Harness-specific invocation"):
            self.validate()

    def test_technical_method_needs_no_writing_dependency(self):
        path = self.root / "consumer/SKILL.md"
        path.write_text(path.read_text().replace(
            'Use the `writing` skill before drafting or revising prose.\n', ''))
        self.assertEqual(self.validate(), {"writing", "consumer"})

    def test_cross_owner_reference_link(self):
        path = self.root / "writing/references/internal.md"
        path.parent.mkdir()
        path.write_text('# Internal\n')
        self.append("consumer", '\nRead [another owner\'s\nmethod](../writing/references/internal.md).\n')
        with self.assertRaisesRegex(ValueError, "Cross-skill file link"):
            self.validate()

    def test_raw_cross_owner_reference(self):
        self.append("consumer", '\nRead `/suite/writing/references/internal.md`.\n')
        with self.assertRaisesRegex(ValueError, "Cross-skill raw file path"):
            self.validate()


if __name__ == "__main__":
    unittest.main()
