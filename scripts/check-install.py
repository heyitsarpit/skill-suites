#!/usr/bin/env python3
"""Install each suite separately and together, checking both agent layouts."""
import argparse
import hashlib
import importlib.util
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[1]
SUITE = REPOSITORY / "suites/workflow"
module = importlib.util.spec_from_file_location("suite_validation", REPOSITORY / "scripts/validate-suite.py")
validation = importlib.util.module_from_spec(module)
module.loader.exec_module(validation)


def install_suite(source, project, version):
    command = ["npx", "--yes", f"skills@{version}", "add", str(source),
               "--skill", "*", "--agent", "codex", "claude-code", "--yes"]
    result = subprocess.run(command, cwd=project, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(result.stdout + result.stderr)


def check_installed_files(project, sources):
    entries = [entry for source in sources for entry in source.glob("*/SKILL.md")]
    expected = {entry.parent.name for entry in entries}
    if len(expected) != len(entries):
        raise ValueError("Duplicate skill names across selected suites")
    for agent in (".agents", ".claude"):
        installed = project / agent / "skills"
        actual = {entry.parent.name for entry in installed.glob("*/SKILL.md")}
        if actual != expected:
            raise ValueError(f"Incorrect suite selection for {agent}: {actual ^ expected}")
        for entry in entries:
            source = entry.parent
            target = installed / source.name
            source_files = {p.relative_to(source) for p in source.rglob("*") if p.is_file()}
            target_files = {p.relative_to(target) for p in target.rglob("*") if p.is_file()}
            if source_files != target_files:
                raise ValueError(f"Installed file inventory differs: {target}")
            for relative in source_files:
                if (source / relative).read_bytes() != (target / relative).read_bytes():
                    raise ValueError(f"Installed content differs: {target / relative}")
                if (project / ".agents/skills" / source.name / relative).resolve() != (
                        project / ".claude/skills" / source.name / relative).resolve():
                    raise ValueError(f"Agents do not share installed file: {relative}")
        if any(path.name not in expected for path in installed.iterdir()):
            raise ValueError(f"Non-skill source material installed: {installed}")


def check_workflow(project):
    """Exercise installed references alongside real Plan, Task and Spec records."""
    def run(*args, text=None):
        result = subprocess.run(["workflow", *args, "--root", str(project)], cwd=project,
                                input=text, capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(result.stdout + result.stderr)
        return result.stdout

    run("init")
    plan = project / "workflow/plans/InstallProbe.plan"
    plan.write_text("plan InstallProbe\ntitle Install probe\ngoal\n"
                    "    Verify installed workflow records.\noutcomes\n"
                    "    O1 The installed project validates.\n")
    run("create", "epic", "--id", "InstallProbe", "--set", "title=Install probe",
        "--set", "status=active")
    run("create", "phase", "--epic", "InstallProbe", "--id", "P1",
        "--set", "title=Verify")
    run("create", "task", "--epic", "InstallProbe", "--phase", "P1", "--id", "T1",
        "--set", "title=Verify installation", "--set", "status=open",
        "--set", "priority=medium")
    run("link", "@task.InstallProbe.T1", "@plan.InstallProbe.O1", "--type", "satisfies")
    run("create", "spec", "--id", "InstallProbe", "--path", "src/install.spec",
        "--set", "status=proposed", "--set", "basis=Installation probe",
        "--set", "location=src/install", "--file", "body=-",
        text="requirements\n    R1 Validate the installed project\n"
             "        source Installation probe.\n        must Workflow records must validate.\n"
             "open\n    Q1 Implement the probe.\ncoverage\n    @R1\n"
             "        enforced_by Proposed probe.\n        open_by [@Q1]\n")
    run("link", "@spec.InstallProbe", "@task.InstallProbe.T1", "--type", "spec-trace")
    run("format", "--write")
    run("index")
    run("check")
    run("format", "--check")
    if json.loads(run("next", "--epic", "InstallProbe", "--json"))["task"] is None:
        raise ValueError("Valid installation probe Task is not ready")
    print("PASS: installed suite + linked Plan/Task/Spec; global validation and readiness")


def check_install(version, require_workflow=False):
    has_workflow = shutil.which("workflow") is not None
    if require_workflow and not has_workflow:
        raise RuntimeError("workflow CLI is required for this installation check")
    expected = validation.validate(SUITE)
    source_lint = SUITE / "workflow-configuration/references/tools.md"
    source_hash = hashlib.sha256(source_lint.read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory(prefix="workflow-install-") as folder:
        project = Path(folder)
        install_suite(SUITE, project, version)
        check_installed_files(project, [SUITE])
        for agent in (".agents", ".claude"):
            installed = project / agent / "skills"
            if validation.validate(installed) != expected:
                raise ValueError(f"Incomplete installation: {agent}")
            for internal in ("AGENTS.md", "outline.md", "scripts", ".github"):
                if (installed / internal).exists():
                    raise ValueError(f"Internal source material installed: {internal}")
        codex_lint = project / ".agents/skills/workflow-configuration/references/tools.md"
        claude_lint = project / ".claude/skills/workflow-configuration/references/tools.md"
        if codex_lint.resolve() != claude_lint.resolve():
            raise ValueError("Agents do not share the project lint reference")
        codex_lint.write_text(codex_lint.read_text() + "\nTemporary setup-edit probe.\n")
        if "Temporary setup-edit probe." not in claude_lint.read_text():
            raise ValueError("Setup edit not visible to both agents")
        if hashlib.sha256(source_lint.read_bytes()).hexdigest() != source_hash:
            raise ValueError("Installation changed the source lint reference")
        if has_workflow:
            check_workflow(project)
        else:
            print("SKIP: workflow integration; install the CLI and use --require-workflow")
    specialists = sorted(p for p in (REPOSITORY / "suites").iterdir()
                         if p.is_dir() and p != SUITE)
    for source in specialists:
        with tempfile.TemporaryDirectory(prefix=f"{source.name}-install-") as folder:
            project = Path(folder)
            install_suite(source, project, version)
            check_installed_files(project, [source])
        print(f"PASS: isolated {source.name} suite; exact files; no other suites or archives")
    with tempfile.TemporaryDirectory(prefix="combined-skills-install-") as folder:
        project = Path(folder)
        for source in [SUITE, *specialists]:
            install_suite(source, project, version)
        check_installed_files(project, [SUITE, *specialists])
        print("PASS: combined suites; exact files; shared agent copies; no archive installed")
    print(f"PASS: skills@{version}; Codex + Claude; shared editable config; source unchanged")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli-version", default="1.7.2")
    parser.add_argument("--require-workflow", action="store_true")
    args = parser.parse_args()
    check_install(args.cli_version, args.require_workflow)
