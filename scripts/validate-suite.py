#!/usr/bin/env python3
"""Validate skill metadata, declared dependencies, invocation policies, and packaged links."""
import argparse
import re
from pathlib import Path

import yaml

KINDS = ("principle", "policy", "procedure", "playbook")
PREFIX_KIND = {"principle-": "principle", "policy-": "policy", "playbook-": "playbook"}
ENTRY_POINTS = ("workflow", "to-epic", "build-a-loop", "collaboration")


def heading_id(text):
    text = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", text).lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


TERM_COPIES = {"build-a-loop": "to-epic"}


def terms(entry):
    """The bullet entries of a SKILL.md's Terms section, keyed by their bold name."""
    section = entry.read_text().partition("\n## Terms\n")[2].split("\n## ", 1)[0]
    return {match.group(1): match.group(0).strip() for match in re.finditer(
        r"^- \*\*(.+?):\*\*.*?(?=^- |^\S|\Z)", section, re.M | re.S)}


def frontmatter(entry):
    parts = entry.read_text().split("---", 2)
    if len(parts) != 3 or parts[0].strip():
        raise ValueError(f"Missing YAML frontmatter: {entry}")
    return yaml.safe_load(parts[1])


def expected_kind(name):
    for prefix, kind in PREFIX_KIND.items():
        if name.startswith(prefix):
            return kind
    return "procedure"


def validate(root, retired=()):
    """Validate the suite at root. Retired names must not appear as backticked references."""
    root = Path(root)
    entries = sorted(root.glob("*/SKILL.md"))
    if not entries:
        raise ValueError(f"No skills in {root}")
    metas = {}
    for entry in entries:
        meta = frontmatter(entry)
        name = meta["name"]
        if name != entry.parent.name or name in metas:
            raise ValueError(f"Invalid or repeated skill name: {entry}")
        if not isinstance(meta.get("description"), str) or not meta["description"].strip():
            raise ValueError(f"Missing description: {entry}")
        kind = meta.get("metadata", {}).get("kind")
        if kind not in KINDS or kind != expected_kind(name):
            raise ValueError(f"Kind {kind!r} does not match the name prefix: {entry}")
        policy = yaml.safe_load((entry.parent / "agents/openai.yaml").read_text()) or {}
        implicit = policy.get("policy", {}).get("allow_implicit_invocation", True)
        expected_implicit = name in ENTRY_POINTS or kind == "playbook"
        if implicit is not expected_implicit:
            raise ValueError(f"Invalid Codex implicit invocation policy: {entry}; "
                             f"expected {expected_implicit}")
        if meta.get("disable-model-invocation", False):
            raise ValueError(f"Suite packages must stay model-invocable: {entry}")
        metas[name] = meta
    declared = 0
    for name, meta in metas.items():
        fields = meta.get("metadata", {})
        for field, allowed in (("applies", ("principle", "policy")), ("uses", ("procedure",))):
            values = fields.get(field, [])
            if not isinstance(values, list):
                raise ValueError(f"metadata.{field} must be a list: {name}")
            for target in values:
                if target not in metas:
                    raise ValueError(f"Unknown name in {name} metadata.{field}: {target}")
                if metas[target]["metadata"]["kind"] not in allowed:
                    raise ValueError(f"{name} metadata.{field} lists a {field} it cannot: {target}")
                if target == name:
                    raise ValueError(f"{name} metadata.{field} lists itself")
                declared += 1
        if "uses" in fields and fields["kind"] != "playbook":
            raise ValueError(f"Only playbooks declare metadata.uses: {name}")
    for copy, source in TERM_COPIES.items():
        if copy in metas and source in metas:
            owned = terms(root / source / "SKILL.md")
            for name, text in terms(root / copy / "SKILL.md").items():
                if owned.get(name) != text:
                    raise ValueError(f"Term {name!r} in {copy} differs from {source}'s Terms")
    links = 0
    for entry in entries:
        for document in entry.parent.rglob("*.md"):
            content = document.read_text()
            if re.search(r"Call\s+the\s+Skill\s+tool\s+with", content):
                raise ValueError(f"Harness-specific invocation in {document}")
            if re.search(r"Use\s+the\s+`[a-z0-9-]+`\s+skill", content):
                raise ValueError(f"Old 'Use the `name` skill' phrasing in {document}")
            for token in re.findall(r"`([a-z0-9-]+)`", content):
                if token in retired:
                    raise ValueError(f"Reference to retired package in {document}: {token}")
            for token, anchor in re.findall(
                    r"(?<![\w-])skill:([a-z0-9][a-z0-9-]*[a-z0-9])(?:#([a-z0-9][a-z0-9_-]*))?", content):
                if token in retired:
                    raise ValueError(f"Reference to retired package in {document}: {token}")
                if token not in metas:
                    raise ValueError(f"Unknown package in {document}: skill:{token}")
                if anchor:
                    owner = (root / token / "SKILL.md").read_text()
                    if anchor not in {heading_id(h) for h in re.findall(r"^#+\s+(.+)$", owner, re.M)}:
                        raise ValueError(f"Broken heading link in {document}: skill:{token}#{anchor}")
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
                if relative and relative.parts[0] in metas and relative.parts[0] != entry.parent.name:
                    raise ValueError(f"Cross-skill file link in {document}: {link}; name the owner")
                if anchor:
                    headings = re.findall(r"^#+\s+(.+)$", target.read_text(), re.M)
                    if anchor not in {heading_id(h) for h in headings}:
                        raise ValueError(f"Broken heading link in {document}: {link}")
                links += 1
            for other, internal in re.findall(
                    r"(?:\.\./|(?<!skills)/|`)([a-z0-9-]+)/(references/[^\s`),]+|SKILL\.md)", content):
                if other in metas and other != entry.parent.name:
                    raise ValueError(f"Cross-skill raw file path in {document}: {other}/{internal}")
    print(f"PASS: {len(metas)} packages; {declared} declared dependencies; {links} packaged links")
    return set(metas)


# Packages removed from the suite. Their text lives in Git history; the names must not come back as
# references.
RETIRED = frozenset({
    "arena", "attack-the-premise", "automate-me", "derive-guidance", "design-for-performance",
    "implement-task", "issue-intake", "orchestrate", "restate-goals",
    "roadmap", "setup-workflow", "teach", "to-loop", "work-reduction",
    "workflow-cli", "workflow-configuration",
})


if __name__ == "__main__":
    repository = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=repository / "suites/workflow")
    args = parser.parse_args()
    validate(args.root, RETIRED)
