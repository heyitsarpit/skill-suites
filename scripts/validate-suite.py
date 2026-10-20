#!/usr/bin/env python3
"""Validate skill metadata, invocation policies, and packaged relative links."""
import argparse
import re
from pathlib import Path

import yaml


def heading_id(text):
    text = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", text).lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def validate(root):
    root = Path(root)
    entries = sorted(root.glob("*/SKILL.md"))
    if not entries:
        raise ValueError(f"No skills in {root}")
    names = set()
    links = 0
    for entry in entries:
        text = entry.read_text()
        parts = text.split("---", 2)
        if len(parts) != 3 or parts[0].strip():
            raise ValueError(f"Missing YAML frontmatter: {entry}")
        meta = yaml.safe_load(parts[1])
        name = meta["name"]
        if name != entry.parent.name or name in names:
            raise ValueError(f"Invalid or repeated skill name: {entry}")
        names.add(name)
        if not isinstance(meta.get("description"), str) or not meta["description"].strip():
            raise ValueError(f"Missing description: {entry}")
        if meta.get("metadata", {}).get("kind") not in ("principle", "procedure", "policy"):
            raise ValueError(f"Invalid skill kind: {entry}")
        policy = yaml.safe_load((entry.parent / "agents/openai.yaml").read_text()) or {}
        disabled = meta.get("disable-model-invocation", False)
        implicit = policy.get("policy", {}).get("allow_implicit_invocation", True)
        expected_implicit = name == "workflow"
        if implicit is not expected_implicit:
            raise ValueError(f"Invalid Codex implicit invocation policy: {entry}; "
                             f"expected {expected_implicit}")
        if disabled and implicit:
            raise ValueError(f"User-only skill must disable implicit invocation: {entry}")
    calls = 0
    for entry in entries:
        for document in entry.parent.rglob("*.md"):
            content = document.read_text()
            if re.search(r"Call\s+the\s+Skill\s+tool\s+with", content):
                raise ValueError(f"Harness-specific invocation in {document}; use the named skill")
            for name in re.findall(r'Use\s+the\s+`([a-z0-9-]+)`\s+skill', content):
                if name not in names:
                    raise ValueError(f"Unknown invoked skill in {document}: {name}")
                target = root / name
                meta = yaml.safe_load((target / "SKILL.md").read_text().split("---", 2)[1])
                if meta.get("disable-model-invocation", False):
                    raise ValueError(f"Internally called skill disables model invocation: {name}")
                calls += 1
            for link in re.findall(r"\]\(([^)]+)\)", content):
                if re.match(r"[a-z]+:", link):
                    continue
                path, _, anchor = link.partition("#")
                target = (document.parent / path if path else document).resolve()
                if not target.is_file():
                    raise ValueError(f"Broken link in {document}: {link}")
                try:
                    relative = target.relative_to(root.resolve())
                except ValueError:
                    relative = None
                if relative and relative.parts[0] in names and relative.parts[0] != entry.parent.name:
                    raise ValueError(f"Cross-skill file link in {document}: {link}; invoke its owner")
                if anchor:
                    headings = re.findall(r"^#+\s+(.+)$", target.read_text(), re.M)
                    if anchor not in {heading_id(h) for h in headings}:
                        raise ValueError(f"Broken heading link in {document}: {link}")
                links += 1
            # Catch raw source paths too. Setup's authorized configuration writes are distinct
            # from reading another owner's internal procedures.
            for other, internal in re.findall(
                    r"(?:\.\./|/|`)([a-z0-9-]+)/(references/[^\s`),]+|SKILL\.md)", content):
                if other in names and other != entry.parent.name:
                    if entry.parent.name == "setup-workflow" and other == "workflow-configuration":
                        continue
                    raise ValueError(f"Cross-skill raw file path in {document}: {other}/{internal}")
    print(f"PASS: {len(names)} skills; {links} packaged links; {calls} named skill calls")
    return names


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1] / "suites/workflow")
    args = parser.parse_args()
    validate(args.root)
