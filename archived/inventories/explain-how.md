# Inventory: explain-how

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Explain how existing software works, including architecture, runtime flow, protocols, and current ownership. | suites/workflow/explain-how/SKILL.md:3-5 | rule |
| I2 | Use for “how does X work” or a code walkthrough. | suites/workflow/explain-how/SKILL.md:5 | routing |
| I3 | Use `why` for motivation. | suites/workflow/explain-how/SKILL.md:5-6 | routing |
| I4 | Use `change-impact` to investigate where a requested change belongs, reuse, and downstream safety. | suites/workflow/explain-how/SKILL.md:6 | routing |
| I5 | Treat this skill as a procedure. | suites/workflow/explain-how/SKILL.md:7-8 | definition |
| I6 | Build a mental model for a senior engineer joining the subsystem. | suites/workflow/explain-how/SKILL.md:13-14 | rule |
| I7 | Skip line-by-line source narration. | suites/workflow/explain-how/SKILL.md:14 | rule |
| I8 | Direct invocation returns an explanation; it does not start planning or create workflow artifacts. | suites/workflow/explain-how/SKILL.md:15 | rule |
| I9 | Agents inspect code without modifying it. | suites/workflow/explain-how/SKILL.md:17 | rule |
| I10 | Reuse supplied findings and relevant Specs. | suites/workflow/explain-how/SKILL.md:18 | rule |
| I11 | Treat Specs as descriptions of intended contracts. | suites/workflow/explain-how/SKILL.md:18-19 | rule |
| I12 | Trace current code. | suites/workflow/explain-how/SKILL.md:19 | rule |
| I13 | Distinguish source inspection from executed behavior. | suites/workflow/explain-how/SKILL.md:19 | rule |
| I14 | Expose disagreements and uncertainty. | suites/workflow/explain-how/SKILL.md:19 | rule |
| I15 | Missing Specs do not block an explanation. | suites/workflow/explain-how/SKILL.md:20 | exception |
| I16 | Use `why` for historical motivation. | suites/workflow/explain-how/SKILL.md:20 | routing |
| I17 | For an assigned investigation angle, read the explorer guidance. | suites/workflow/explain-how/SKILL.md:21 | routing |
| I18 | Apply explorer guidance to the supplied question and angle. | suites/workflow/explain-how/SKILL.md:22 | rule |
| I19 | For an assigned investigation angle, return evidence and gaps. | suites/workflow/explain-how/SKILL.md:22-23 | rule |
| I20 | For an assigned investigation angle, do not enter the complexity procedure below. | suites/workflow/explain-how/SKILL.md:23 | exception |
| I21 | For an assigned investigation angle, do not spawn explorers. | suites/workflow/explain-how/SKILL.md:23 | exception |
| I22 | For an assigned investigation angle, do not synthesize an explanation. | suites/workflow/explain-how/SKILL.md:23 | exception |
| I23 | Human-facing synthesis is needed only when an explanation is requested. | suites/workflow/explain-how/SKILL.md:24 | qualifier |
| I24 | Do not restart a whole-subsystem investigation. | suites/workflow/explain-how/SKILL.md:25 | rule |
| I25 | Use `policy-writing` when drafting the requested explanation. | suites/workflow/explain-how/SKILL.md:26 | routing |
| I26 | Skip `policy-writing` for evidence-only work. | suites/workflow/explain-how/SKILL.md:26 | exception |
| I27 | If the scope is ambiguous, state your interpretation and explore. | suites/workflow/explain-how/SKILL.md:30 | rule |
| I28 | The user can redirect an interpretation of ambiguous scope. | suites/workflow/explain-how/SKILL.md:30 | qualifier |
| I29 | A simple question is a single module, a small utility, or a narrow question such as “how does function X work.” | suites/workflow/explain-how/SKILL.md:32-33 | definition |
| I30 | For a simple question, explore and explain in a single pass. | suites/workflow/explain-how/SKILL.md:33 | step |
| I31 | For a simple question, go to Step 2b. | suites/workflow/explain-how/SKILL.md:33 | step |
| I32 | A complex question is a subsystem spanning multiple files or services, a cross-cutting feature, or a full architectural overview. | suites/workflow/explain-how/SKILL.md:34-35 | definition |
| I33 | For a complex question, use Step 2a for parallel exploration or Step 2b for serial exploration. | suites/workflow/explain-how/SKILL.md:35 | step |
| I34 | If supplied findings already cover the question, go to Step 3. | suites/workflow/explain-how/SKILL.md:36 | qualifier |
| I35 | When in doubt, take the simple path. | suites/workflow/explain-how/SKILL.md:38 | rule |
| I36 | For complex questions using Step 2a, decompose the question into 2 to 4 exploration angles. | suites/workflow/explain-how/SKILL.md:42 | threshold |
| I37 | Make each exploration angle a distinct slice of the subsystem. | suites/workflow/explain-how/SKILL.md:42 | rule |
| I38 | Spawn all explorers in a single message. | suites/workflow/explain-how/SKILL.md:42-43 | step |
| I39 | Each explorer owns one angle. | suites/workflow/explain-how/SKILL.md:45 | rule |
| I40 | Each explorer returns source locations, runtime flow, and unresolved gaps. | suites/workflow/explain-how/SKILL.md:45 | rule |
| I41 | Give each explorer the prompt in `references/explorer-prompt.md` with its angle filled in. | suites/workflow/explain-how/SKILL.md:47 | step |
| I42 | After giving each explorer its prompt, go to Step 3. | suites/workflow/explain-how/SKILL.md:47-48 | step |
| I43 | For simple or serial questions, combine exploration and explanation using `references/explainer-prompt.md`. | suites/workflow/explain-how/SKILL.md:50-52 | step |
| I44 | For bounded internal findings, return relevant facts and stop. | suites/workflow/explain-how/SKILL.md:53 | qualifier |
| I45 | Otherwise, go to Step 4. | suites/workflow/explain-how/SKILL.md:54 | qualifier |
| I46 | For a requested explanation on a complex question, synthesize every explorer’s findings using `references/explainer-prompt.md`. | suites/workflow/explain-how/SKILL.md:56-59 | step |
| I47 | For bounded internal findings, return them without a full explanation. | suites/workflow/explain-how/SKILL.md:60 | qualifier |
| I48 | Present the explanation with light edits for clarity or context. | suites/workflow/explain-how/SKILL.md:62-64 | step |
| I49 | Use the sections defined in `references/explainer-prompt.md`: Overview, Key Concepts, How It Works, Where Things Live, and Gotchas. | suites/workflow/explain-how/SKILL.md:66-69 | rule |
| I50 | Drop output sections that do not apply. | suites/workflow/explain-how/SKILL.md:68-69 | exception |
| I51 | Treat the Teach section as verbatim content of the archived `teach` package that a later rewrite integrates. | suites/workflow/explain-how/SKILL.md:71-73 | definition |
| I52 | Use `policy-writing` before drafting or revising prose. | suites/workflow/explain-how/SKILL.md:75 | routing |
| I53 | Explain what a thing is, how it works, and why it is built that way in one plain account at the person’s pace. | suites/workflow/explain-how/SKILL.md:79-80 | rule |
| I54 | The goal is understanding, not changing the software. | suites/workflow/explain-how/SKILL.md:80 | rule |
| I55 | Teach sits on top of `explain-how` and `explain-why`. | suites/workflow/explain-how/SKILL.md:82 | routing |
| I56 | Blend the findings from `explain-how` and `explain-why` into one explanation. | suites/workflow/explain-how/SKILL.md:83-84 | rule |
| I57 | Lead with what matters to the person. | suites/workflow/explain-how/SKILL.md:84 | rule |
| I58 | Go deeper when asked. | suites/workflow/explain-how/SKILL.md:84 | qualifier |
| I59 | Reword freely for teaching, except for `why`’s confidence language. | suites/workflow/explain-how/SKILL.md:85 | exception |
| I60 | Treat `why`’s hedges as findings, not style. | suites/workflow/explain-how/SKILL.md:85-86 | rule |
| I61 | Reuse supplied findings. | suites/workflow/explain-how/SKILL.md:86 | rule |
| I62 | Treat missing rationale as a gap, not permission to invent intent. | suites/workflow/explain-how/SKILL.md:86 | rule |
| I63 | Choose what the person needs to understand. | suites/workflow/explain-how/SKILL.md:88 | step |
| I64 | Read why they are asking and what they already know from the conversation, rather than quizzing them. | suites/workflow/explain-how/SKILL.md:88-89 | rule |
| I65 | Adjust depth to whether the reader is changing, reviewing, debugging, or learning the subsystem. | suites/workflow/explain-how/SKILL.md:89-90 | rule |
| I66 | Skip what the reader plainly already knows. | suites/workflow/explain-how/SKILL.md:90 | rule |
| I67 | Let how and why do the work. | suites/workflow/explain-how/SKILL.md:91 | step |
| I68 | Read code to orient yourself, then apply the relevant skill. | suites/workflow/explain-how/SKILL.md:91 | step |
| I69 | For a subsystem, use both how and why. | suites/workflow/explain-how/SKILL.md:92 | qualifier |
| I70 | One skill may suffice for a small question. | suites/workflow/explain-how/SKILL.md:92 | exception |
| I71 | Independent investigations can run in parallel. | suites/workflow/explain-how/SKILL.md:92-93 | qualifier |
| I72 | Limit the investigation to the question and relevant sources. | suites/workflow/explain-how/SKILL.md:94 | rule |
| I73 | Reuse existing evidence. | suites/workflow/explain-how/SKILL.md:94 | rule |
| I74 | Distinguish intended Spec contracts from current code. | suites/workflow/explain-how/SKILL.md:95 | rule |
| I75 | Preserve unresolved conflicts. | suites/workflow/explain-how/SKILL.md:95 | rule |
| I76 | Start with a plain definition. | suites/workflow/explain-how/SKILL.md:96 | step |
| I77 | Name the thing and what it does, then tie it to this case. | suites/workflow/explain-how/SKILL.md:96-97 | rule |
| I78 | Explain the problem it solves. | suites/workflow/explain-how/SKILL.md:97 | rule |
| I79 | Explain its mechanism. | suites/workflow/explain-how/SKILL.md:97 | rule |
| I80 | Explain its rationale. | suites/workflow/explain-how/SKILL.md:97 | rule |
| I81 | Explain relevant edge cases. | suites/workflow/explain-how/SKILL.md:97 | qualifier |
| I82 | Walk through what happens as the consumer uses it when that makes the mechanism clearer. | suites/workflow/explain-how/SKILL.md:98 | qualifier |
| I83 | Listing functions and constants is reference, not teaching. | suites/workflow/explain-how/SKILL.md:99 | definition |
| I84 | Give the smallest complete answer first, a sentence or two, then let the reader ask for another layer. | suites/workflow/explain-how/SKILL.md:99-100 | rule |
| I85 | For a requested walkthrough or a one-shot explanation, give the needed account without forcing additional turns. | suites/workflow/explain-how/SKILL.md:100-101 | exception |
| I86 | Keep the explanation a conversation. | suites/workflow/explain-how/SKILL.md:102 | rule |
| I87 | Follow the reader’s direction. | suites/workflow/explain-how/SKILL.md:102 | rule |
| I88 | Do not quiz the reader. | suites/workflow/explain-how/SKILL.md:102-103 | exception |
| I89 | Do not force recaps. | suites/workflow/explain-how/SKILL.md:103 | exception |
| I90 | Do not use “say it back.” | suites/workflow/explain-how/SKILL.md:103 | exception |
| I91 | Do not announce pauses. | suites/workflow/explain-how/SKILL.md:103 | exception |
| I92 | Do not declare that a part is difficult or important. | suites/workflow/explain-how/SKILL.md:103-104 | exception |
| I93 | When you would pause, stop and let the reader respond. | suites/workflow/explain-how/SKILL.md:104 | step |
| I94 | Do not turn the explanation into a report about which skills or agents ran. | suites/workflow/explain-how/SKILL.md:104-105 | exception |
| I95 | Show the relevant code, diff, debugger view, or a small diagram when it explains faster than prose. | suites/workflow/explain-how/SKILL.md:106-107 | qualifier |
| I96 | Build a complicated picture in stages rather than presenting every moving part at once. | suites/workflow/explain-how/SKILL.md:107-108 | rule |
| I97 | The example stages are first A → B, then add C, then the return edge when relevant. | suites/workflow/explain-how/SKILL.md:108 | example |
| I98 | Match the medium to the question and available tools. | suites/workflow/explain-how/SKILL.md:109 | rule |
| I99 | A simple point needs no figure. | suites/workflow/explain-how/SKILL.md:109-110 | exception |
| I100 | Image generation is not required. | suites/workflow/explain-how/SKILL.md:110 | exception |
| I101 | Use plain spoken language. | suites/workflow/explain-how/SKILL.md:112 | rule |
| I102 | Use concrete mechanisms. | suites/workflow/explain-how/SKILL.md:112 | rule |
| I103 | Use one name per concept. | suites/workflow/explain-how/SKILL.md:112 | rule |
| I104 | Be tight, not terse. | suites/workflow/explain-how/SKILL.md:112-113 | qualifier |
| I105 | Retain the detail that makes the idea understandable. | suites/workflow/explain-how/SKILL.md:113 | rule |
| I106 | Do not replace technical qualifications with a tidier but stronger claim. | suites/workflow/explain-how/SKILL.md:113-114 | exception |
| I107 | The reply is the explanation itself, never a report about what you delivered. | suites/workflow/explain-how/SKILL.md:116 | rule |
| I108 | Lead with the main point. | suites/workflow/explain-how/SKILL.md:116-117 | rule |
| I109 | Then give the account of what it is, how it works, and what evidence supports its rationale. | suites/workflow/explain-how/SKILL.md:117 | rule |
| I110 | Direct invocation does not create Plans, Tasks, or Specs or authorize code changes. | suites/workflow/explain-how/SKILL.md:118 | rule |