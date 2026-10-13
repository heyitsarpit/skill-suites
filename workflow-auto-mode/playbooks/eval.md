# Eval

The output is evidence about guidance and a recommendation; candidates should experience an ordinary
task.

1. `agent:evaluation-designer`: State the variants, target behavior, realistic tasks, trial count,
   models, and budget. Run [eval](../../eval/SKILL.md) with 3–6 gradeable criteria and executable
   outcome checks.
2. `agent:setup-owner`: Give each trial its raw task and permitted workspace. Hold the rubric,
   answer key, suspected defect, other candidates, and model/variant labels out of its context.
   Check actual tool access; separate directories alone are not security isolation. Disclose any
   blinding limit.
3. `agent:workflow-coordinator`: Dispatch trials with the owners appropriate to their ordinary
   tasks. Have each worker retain artifacts, checks, and scoped activity. Keep failed, blocked, and
   missing runs; do not grade skill use from self-report.
4. `agent:evaluation-judge`: Score neutral-labelled outputs against the private rubric. Use
   configured model diversity when available; disclose same-family limits and hidden identity leaks.
5. `agent:acceptance-checker`: Read every output end to end, rerun outcome checks, and inspect
   decisive actions. Resolve disagreement against artifacts. Separate product quality from following
   the intended method.
6. `agent:evidence-synthesizer`: Recommend adopt, revise, retain, or inconclusive. A single
   successful task proves only that case. Hand authorized guidance revisions to `agent:skill-author`
   through [Authoring a skill](authoring-a-skill.md) and rerun affected cases.

**Reply:** variants, rubric, counts/conditions, verdicts, failures, evidence, recommendation,
limits.
