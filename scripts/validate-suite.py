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
        policy = yaml.safe_load((entry.parent / "agents/openai.yaml").read_text())
        explicit = name != "workflow-auto-mode"
        if bool(meta.get("disable-model-invocation", False)) != explicit:
            raise ValueError(f"Invalid invocation setting: {entry}")
        implicit = policy.get("policy", {}).get("allow_implicit_invocation", True)
        if implicit == explicit:
            raise ValueError(f"Invalid Codex invocation policy: {entry}")
        for document in entry.parent.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", document.read_text()):
                if re.match(r"[a-z]+:", link):
                    continue
                path, _, anchor = link.partition("#")
                target = document.parent / path if path else document
                if not target.is_file():
                    raise ValueError(f"Broken link in {document}: {link}")
                if anchor:
                    headings = re.findall(r"^#+\s+(.+)$", target.read_text(), re.M)
                    if anchor not in {heading_id(h) for h in headings}:
                        raise ValueError(f"Broken heading link in {document}: {link}")
                links += 1
    print(f"PASS: {len(names)} skills; {links} packaged links")
    return names


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    validate(args.root)
