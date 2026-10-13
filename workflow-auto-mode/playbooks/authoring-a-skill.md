# Authoring a skill

**You own the package's prescription and cohesion. Write a method a fresh agent can execute.**
For learning without a clear model, use [derive-guidance](../../derive-guidance/SKILL.md) first.

1. Read the requested purpose, existing package, suite conventions, and relevant owners.
   State trigger, inputs, permitted writes, output locations, actions, and completion evidence.
   Extend an existing owner when it already covers the method.
2. Apply [writing](../../writing/SKILL.md). Lead with prescriptions. Name actual paths and supported
   commands. Link each required principle or helper at its trigger, including what to apply or
   return.
   Inline short instructions; keep substantial conditional detail in references.
3. Align with [keep-intent-aligned](../../keep-intent-aligned/SKILL.md) and
   [encode-lessons-in-structure](../../encode-lessons-in-structure/SKILL.md). Resolve competing
   rules
   with their owner. Keep proposal, accepted guidance, and structural enforcement distinct.
4. Write the agreed package at its supplied or established location. Preserve unrelated metadata.
   Follow the suite's kind and invocation conventions; do not invent a platform configuration
   format.
5. Check frontmatter, name, links, policy, and the full diff. Run the available validator and every
   new executable helper. Use [Eval](eval.md) when routing or behavior needs realistic evidence.
6. Return files and checks. Apply only changes within the current grant. Publication uses
   [Opening a PR](opening-a-pr.md) when requested; structural validity alone proves no behavior.

**Reply:** package, decision-changing prescriptions, reused owners, validation, and behavior limits.
