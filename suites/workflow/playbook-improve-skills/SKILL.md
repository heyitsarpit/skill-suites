---
name: playbook-improve-skills
description: >-
  Improve this skill suite or a project's skills: learn from a session, write or revise a package,
  and prove the change with trials in Codex and Claude Code. Use for "reflect", "write a skill",
  "fix this skill", or "does this skill actually work?".
metadata:
  kind: playbook
  uses: [reflect, eval]
  applies:
    - principle-design-for-verification
    - principle-enforce-with-structure
    - principle-claim-only-what-you-checked
    - policy-writing
    - policy-authority
    - policy-delegation
---

# Improve Skills

- **Reads:** sessions, the packages involved, the suite's DESIGN.md when editing this suite.
- **Writes:** package edits, new packages, checks, or preference blocks, each only with approval.
- **Endpoint:** approved changes applied and validated, with trial evidence for behavior changes.
  Committing and publishing follow `policy-authority`.
- **Skills:** this playbook is only the outline. Before each step, open the `SKILL.md` of the
  skill it names, in the folder next to this playbook (`<skills-root>/NAME/SKILL.md`), and
  follow that method. Also open the principles and policies listed under its
  `metadata.applies`. Do not run a step from this outline alone.

## Pick the entry

| Starting point | Steps |
|---|---|
| A session with lessons ("reflect") | Learn → Write → Prove |
| An idea for a new or changed package | Write → Prove |
| A doubt ("does this skill work?") | Prove |

## Learn

Run `reflect` on the session. It proposes where each lesson belongs and waits for the user's
approval before applying anything.

## Write

1. **Read first:** the requested purpose, the existing package, DESIGN.md, and the packages that
   own related rules.
2. **Define the package.** State its kind (router, playbook, principle, policy, or skill), its
   trigger, intended reader, inputs, permitted writes, output, and how completion is proved.
   Before drafting, define realistic requests and observable success and failure cases.
   Extend an existing owner when it already covers the method.
3. **Draft under `policy-writing`.** Lead with prescriptions. Name actual paths and supported
   commands. A skill holds its whole method in `SKILL.md`; references hold optional or conditional
   depth. List principles and policies in `metadata.applies`; a playbook lists its skills in
   `metadata.uses`. A skill never requires another procedure skill.
4. **For a substantial rewrite,** inventory every obligation in the old text first and account for
   each one as kept, moved, or dropped with a reason; an independent checker compares the inventory
   with the new text.
5. **Prefer enforcement.** When a rule keeps being broken, add a check
   (`principle-enforce-with-structure`) instead of more prose. Keep proposals, accepted guidance,
   and structural enforcement distinct.
6. **Write and validate.** Write to the established location; preserve unrelated metadata and do
   not invent platform configuration formats. Check frontmatter, names, links, and invocation
   policy with the suite validator, run every new executable helper, and read the full diff.
   Recheck corrected packages. Structural validity proves no behavior.

## Prove

Run `eval` with small realistic trials in both harnesses. Judge from what agents did, not what they
reported. Behavior claims stay open until a trial exercises them.

If you delegate a step, follow `policy-delegation`: hand over installed skill paths, not names.

## Return

Packages changed or added with their revision, owners reused, the prescriptions that change
decisions, validation output, trial results and their limits, and the next recommended step.
