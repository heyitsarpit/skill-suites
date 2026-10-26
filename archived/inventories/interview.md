# Inventory: interview

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Interview the user to develop a shared plan. | interview.md:4 | rule |
| I2 | Use when shaping a project goal, exploring an idea, or resolving design decisions through questions. | interview.md:4-5 | qualifier |
| I3 | Talk through what the user wants to achieve. | interview.md:14 | step |
| I4 | Develop shared understanding of the work being planned. | interview.md:14 | rule |
| I5 | If the user has not supplied a project goal, open with: “What do you want this project to achieve?” | interview.md:15 | exception |
| I6 | Otherwise, start from the supplied goal. | interview.md:16 | exception |
| I7 | Name the consumer and their core workflow. | interview.md:16 | rule |
| I8 | Include maintainers when relevant. | interview.md:16 | qualifier |
| I9 | Judge scope and tradeoffs from their experience, not implementation convenience. | interview.md:17-18 | rule |
| I10 | Guide the user to define verifiable targets and diagnostic tools. | interview.md:20 | rule |
| I11 | Clarify observable outcomes before dependent implementation. | interview.md:21 | rule |
| I12 | Clarify pass conditions before dependent implementation. | interview.md:21 | rule |
| I13 | Cover relevant failure cases for the agreed scope. | interview.md:22 | rule |
| I14 | Cover relevant boundary cases for the agreed scope. | interview.md:22 | rule |
| I15 | Leave missing executable checks explicit as planned work. | interview.md:23 | rule |
| I16 | Use `principle-design-for-verification`. | interview.md:23 | routing |
| I17 | Read supplied Plans before interviewing. | interview.md:25 | step |
| I18 | Read settled decisions before interviewing. | interview.md:25 | step |
| I19 | Surface conflicting commitments. | interview.md:25 | rule |
| I20 | Use `to-plan` to record understanding as it settles. | interview.md:26 | routing |
| I21 | Include the verification strategy as Plan Verification targets. | interview.md:26-27 | rule |
| I22 | Map the discussion as a design tree: each decision branches into decisions that depend on it. | interview.md:29 | definition |
| I23 | The frontier contains decisions whose prerequisites are settled. | interview.md:30 | definition |
| I24 | Work the frontier in rounds. | interview.md:30 | rule |
| I25 | Investigate facts needed by the frontier. | interview.md:32 | step |
| I26 | Finding facts is your job, not the user’s. | interview.md:32 | rule |
| I27 | Pending investigation blocks only the questions that depend on it. | interview.md:32-33 | qualifier |
| I28 | When a consequential technical choice needs stronger methods or evidence, use `reimagine-depth` to propose a stronger investigation brief within the agreed scope. | interview.md:33-35 | routing |
| I29 | For difficult technical choices inspection cannot settle, offer a prototype. | interview.md:35-36 | exception |
| I30 | Explain what the prototype would answer. | interview.md:36 | rule |
| I31 | Estimate the time for the prototype. | interview.md:36 | rule |
| I32 | Recommend whether the evidence is worth the effort. | interview.md:36-37 | rule |
| I33 | Build the prototype only if the user chooses it. | interview.md:37 | exception |
| I34 | Otherwise, keep the uncertainty explicit. | interview.md:37-38 | exception |
| I35 | Discuss any results before asking dependent questions. | interview.md:38 | rule |
| I36 | Keep product preferences with the human. | interview.md:38-39 | rule |
| I37 | Ask independent frontier questions together. | interview.md:40 | rule |
| I38 | Number the questions. | interview.md:40 | rule |
| I39 | Give your recommended answers. | interview.md:40 | rule |
| I40 | Explain material tradeoffs. | interview.md:41 | rule |
| I41 | Keep each round readable. | interview.md:41 | rule |
| I42 | Split a large frontier across rounds. | interview.md:41 | qualifier |
| I43 | Questions that depend on unanswered choices belong to a later round. | interview.md:42 | qualifier |
| I44 | Ask in chat. | interview.md:43 | step |
| I45 | End the turn. | interview.md:43 | step |
| I46 | Wait for answers. | interview.md:43 | step |
| I47 | Do not use background Q&A tools. | interview.md:43 | exception |
| I48 | Use `to-plan` to record material answers and findings before the next dependent round. | interview.md:44 | routing |
| I49 | Recompute the frontier from answers, findings, and the updated Plan. | interview.md:44-45 | step |
| I50 | Format each round like the provided example. | interview.md:47-67 | example |
| I51 | Give each question a numbered label in the form `Q1 — <Decision title>`. | interview.md:50 | example |
| I52 | Include a question, with alternatives and tradeoffs when useful. | interview.md:51 | example |
| I53 | Include an “Answers” section with options and their main tradeoffs. | interview.md:53-55 | example |
| I54 | Include a “Recommendation” with the suggested answer and reason. | interview.md:57 | example |
| I55 | Omit answer choices for open questions. | interview.md:69 | exception |
| I56 | The user can answer in their own words. | interview.md:69 | qualifier |
| I57 | Question numbers label the conversation round. | interview.md:70 | definition |
| I58 | Question numbers are not durable Plan IDs. | interview.md:70 | qualifier |
| I59 | Use concrete scenarios to sharpen vague terms. | interview.md:72 | rule |
| I60 | Use concrete scenarios to expose hidden assumptions. | interview.md:72 | rule |
| I61 | Ask the human for objective-level choices. | interview.md:73 | rule |
| I62 | Ask the human for acceptable tradeoffs. | interview.md:73 | rule |
| I63 | Finish when the planned scope is understood and no consequential assumption remains hidden. | interview.md:75-76 | threshold |
| I64 | Leave explicitly deferred branches visible. | interview.md:76 | rule |
| I65 | Present any remaining disagreement for resolution. | interview.md:76-77 | rule |
| I66 | Present settled intent. | interview.md:77 | rule |
| I67 | Present remaining questions. | interview.md:77 | rule |
| I68 | Present the Plan path and validation result. | interview.md:77-78 | rule |
| I69 | Ask the user to approve the Plan before dependent work. | interview.md:78 | rule |
| I70 | Reuse approval of unchanged Plan content. | interview.md:78 | qualifier |
| I71 | Recommend the next useful action. | interview.md:78-79 | rule |
| I72 | Stop. | interview.md:79 | step |
| I73 | A completed Plan does not start Task preparation or coding. | interview.md:79 | qualifier |