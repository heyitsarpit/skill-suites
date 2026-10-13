# Authoring a skill

For learning without a clear model, assign `agent:learning-analyst` to
[derive-guidance](../../derive-guidance/SKILL.md) first. Requested retrospectives use [Reflect phase
owners](../references/agents.md#conditional-method-phases).

1. `agent:skill-author`: Read the requested purpose, existing package, suite conventions, and
   relevant owners. State trigger, intended reader, established inputs, permitted writes, output,
   and completion proof. Apply [coordination-policy](../../coordination-policy/SKILL.md) to
   multi-role handoffs. Obvious conversational readers need no owner table or additional hierarchy.
   Extend an existing owner when it already covers the method.
2. `agent:skill-author`: Apply [writing](../../writing/SKILL.md). Lead with prescriptions. Name
   actual paths and supported commands. Link each required principle or helper at its trigger,
   including what to apply or return. Inline short instructions; keep substantial conditional or
   role-specific detail in references. Keep agent names and staffing in playbooks; skills define
   reusable methods. Move bootstrap and unresolved authority to their upstream owner before
   shortening leaves. Preserve local operational invariants and direct-entry prerequisites.
3. `agent:skill-author`: Align with [keep-intent-aligned](../../keep-intent-aligned/SKILL.md) and
   [encode-lessons-in-structure](../../encode-lessons-in-structure/SKILL.md). Resolve competing
   rules with their owner. Keep proposal, accepted guidance, and structural enforcement distinct.
4. `agent:skill-author`: Write the agreed package at its supplied or established location. Preserve
   unrelated metadata. Follow the suite's kind and invocation conventions; do not invent a platform
   configuration format.
5. `agent:acceptance-checker`: Check frontmatter, name, links, policy, and the full diff. Run the
   available validator and every new executable helper. Return needed behavioral trials to the
   coordinator for [Eval](eval.md).
6. `agent:workflow-coordinator`: Return files and checks. Publication uses [Opening a
   PR](opening-a-pr.md) when requested; structural validity alone proves no behavior.

**Reply:** package, decision-changing prescriptions, reused owners, validation, and behavior limits.
