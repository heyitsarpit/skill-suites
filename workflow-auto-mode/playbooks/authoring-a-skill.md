# Authoring a skill

**Coordinate this workflow through the role assignments below.**
For learning without a clear model, use [derive-guidance](../../derive-guidance/SKILL.md) first.

1. Skill author: Read the requested purpose, existing package, suite conventions, and relevant
   owners. State trigger, intended reader, established inputs, permitted writes, output, and
   completion proof. Apply [coordination-policy](../../coordination-policy/SKILL.md) to multi-role
   handoffs. Obvious conversational readers need no owner table or additional hierarchy. Extend an
   existing owner when it already covers the method.
2. Skill author: Apply [writing](../../writing/SKILL.md). Lead with prescriptions. Name actual paths
   and supported commands. Link each required principle or helper at its trigger, including what to
   apply or return. Inline short instructions; keep substantial conditional or role-specific detail
   in references. Move bootstrap and unresolved authority to their upstream owner before shortening
   leaves. Preserve local operational invariants and direct-entry prerequisites.
3. Skill author: Align with [keep-intent-aligned](../../keep-intent-aligned/SKILL.md) and
   [encode-lessons-in-structure](../../encode-lessons-in-structure/SKILL.md). Resolve competing
   rules with their owner. Keep proposal, accepted guidance, and structural enforcement distinct.
4. Skill author: Write the agreed package at its supplied or established location. Preserve
   unrelated metadata. Follow the suite's kind and invocation conventions; do not invent a platform
   configuration format.
5. Skill checker: Check frontmatter, name, links, policy, and the full diff. Run the available
   validator and every new executable helper. Use [Eval](eval.md) when routing or behavior needs
   realistic evidence.
6. Coordinator: Return files and checks. Apply only changes within the current grant. Publication
   uses [Opening a PR](opening-a-pr.md) when requested; structural validity alone proves no
   behavior.

**Reply:** package, decision-changing prescriptions, reused owners, validation, and behavior limits.
