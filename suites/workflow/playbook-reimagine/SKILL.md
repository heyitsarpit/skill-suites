---
name: playbook-reimagine
description: >-
  Research stronger approaches before committing to a direction: four independent investigators
  look at speed, purpose, rigor, and techniques from other fields, then one synthesis recommends
  what to pursue. Changes nothing. Use before planning a big change, or when the current approach
  feels like it could be much better.
metadata:
  kind: playbook
  uses: [reimagine-speed, reimagine-altitude, reimagine-depth, reimagine-range]
  applies:
    - principle-claim-only-what-you-checked
    - principle-explain-measurements
    - policy-authority
    - policy-delegation
---

# Reimagine

- **Reads:** the goal, the current approach, constraints, and available evidence.
- **Writes:** nothing in code or records. Researched options only.
- **Endpoint:** a synthesized recommendation with the choices left to the user. Then stop.
  Choosing an option does not start delivery.
- **Skills:** this playbook is only the outline. Before each step, open the `SKILL.md` of the
  skill it names, in the folder next to this playbook (`<skills-root>/NAME/SKILL.md`), and
  follow that method. Also open the principles and policies listed under its
  `metadata.applies`. Do not run a step from this outline alone.

## Steps

1. **Brief four independent investigators** with the same goal, current approach, constraints,
   evidence, and a share of one total time and resource budget. Preserve existing commitments and
   keep proposals distinct from decisions. Follow `policy-delegation`: give each one the installed
   path of its skill below, not its name.

   | Concern | Skill | Returns |
   |---|---|---|
   | Speed | `reimagine-speed` | Baseline, credible comparisons, stretch target |
   | Altitude | `reimagine-altitude` | The purpose behind the request, alternative approaches |
   | Depth | `reimagine-depth` | Stronger methods and evidence, a rewritten brief |
   | Range | `reimagine-range` | Techniques from other fields, ways to test them |

   Require each to research deeply on the internet within its concern: follow promising sources
   beyond search summaries; read primary documentation, papers, measurements, and case studies;
   compare methods and conditions; check consequential claims; and cite sources for
   recommendations. If internet access is unavailable, report the research gap.
   Isolate benchmark scratch files and shared runtimes. Report unavailable capabilities.
   Each investigator may report no useful opportunity; it must not invent one to fill its concern.
2. **Check the results.** Read all four. Check consequential claims against evidence and resolve
   factual conflicts within budget. Expose incompatible assumptions. For each consequential
   recommendation, explain why the evidence applies to this project and which differences in
   workload, environment, or constraints limit the transfer. Name incomplete or failed
   investigations and their effect on the recommendation.
3. **Synthesize.** Remove duplicates. Explain the value and cost of each distinct opportunity and
   recommend what to pursue, with evidence, uncertainty, and how each would be verified. Keep
   measured facts separate from research and hypotheses. Do not adopt proposals or start work.

## Return

Opportunities, the recommendation, evidence links, and the choices that need the user's judgment.
Recommend `playbook-plan` for the chosen direction.
