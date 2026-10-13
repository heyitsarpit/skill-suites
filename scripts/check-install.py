#!/usr/bin/env python3
"""Install the suite in a temporary project and check both agent layouts."""
import argparse
import hashlib
import importlib.util
import subprocess
import tempfile
from pathlib import Path

SUITE = Path(__file__).resolve().parents[1]
module = importlib.util.spec_from_file_location("suite_validation", SUITE / "scripts/validate-suite.py")
validation = importlib.util.module_from_spec(module)
module.loader.exec_module(validation)


def check_install(version):
    expected = validation.validate(SUITE)
    source_lint = SUITE / "setup-workflow/references/lint.md"
    source_hash = hashlib.sha256(source_lint.read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory(prefix="workflow-install-") as folder:
        project = Path(folder)
        command = ["npx", "--yes", f"skills@{version}", "add", str(SUITE),
                   "--skill", "*", "--agent", "codex", "claude-code", "--yes"]
        result = subprocess.run(command, cwd=project, capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(result.stdout + result.stderr)
        for agent in (".agents", ".claude"):
            installed = project / agent / "skills"
            if validation.validate(installed) != expected:
                raise ValueError(f"Incomplete installation: {agent}")
            for internal in ("AGENTS.md", "outline.md", "scripts", ".github"):
                if (installed / internal).exists():
                    raise ValueError(f"Internal source material installed: {internal}")
        codex_lint = project / ".agents/skills/setup-workflow/references/lint.md"
        claude_lint = project / ".claude/skills/setup-workflow/references/lint.md"
        if codex_lint.resolve() != claude_lint.resolve():
            raise ValueError("Agents do not share the project lint reference")
        codex_lint.write_text(codex_lint.read_text() + "\nTemporary setup-edit probe.\n")
        if "Temporary setup-edit probe." not in claude_lint.read_text():
            raise ValueError("Setup edit not visible to both agents")
        if hashlib.sha256(source_lint.read_bytes()).hexdigest() != source_hash:
            raise ValueError("Installation changed the source lint reference")
    print(f"PASS: skills@{version}; Codex + Claude; shared editable config; source unchanged")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli-version", default="1.7.2")
    check_install(parser.parse_args().cli_version)
