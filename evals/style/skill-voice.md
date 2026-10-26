# How a skill should read

Draft for review. Once approved, it becomes part of `policy-writing` for anyone writing a skill.

## The problem with the current text

Most skills read like compressed policy. Every sentence is a rule, nouns are stacked
("complete-path evidence", "snapshot-bound verdict"), the reason behind a rule is missing, and
cautions repeat across skills. A capable reader can decode it, but it reads like a machine wrote
it for a machine, and weaker models drop the parts they cannot decode.

## The voice

Write like a senior colleague briefing a capable teammate who is new to this project. Second
person, plain words, full sentences. Calm and direct, never chatty.

- **Say what the skill is for before what to do.** One short paragraph: the job, when to use it,
  when not to.
- **Give the reason when a rule is not obvious.** One clause is enough: "Split by complete
  behavior, because separate database, API, and UI Tasks leave the feature unfinished until all
  three land." A rule with its reason is remembered and applied sensibly; a bare rule is followed
  literally or not at all.
- **One idea per sentence, but let sentences connect.** "Then", "so", "because", and "otherwise"
  turn a list of commands into a method someone can follow.
- **Show one example in the real format.** A short `.task`, `.plan`, or `.spec` snippet, or real
  code, teaches more than five rules about the format.
- **Name things the way a person would.** "The checks that passed", not "passing evidence".
  "Run it again on the final code", not "obtain results for the final snapshot".
- **Say each rule once.** Rules that apply everywhere (claim only what you checked, authority,
  records) live in their principle or policy, listed in `metadata.applies`. Do not restate them in
  every skill.
- **End with what to return and where to stop.** The reader should know when they are done.

## The shape

```text
# Name
What it is for, when to use it, and when not to (one paragraph).

## Before you start      what to read or check first, only when it matters
## Steps                 numbered; each a bold lead-in and a short paragraph
## Example               one short example in the native format
## Watch out for         the two to four mistakes people actually make
## What to return        the result, then stop
```

Sections are a default, not a form to fill in. A short skill can be three paragraphs.

## Before and after

From `check-task`:

```text
before:
  Check each acceptance claim against actual behavior. Reuse valid evidence; run missing
  checks. Judge whether passing checks cover the agreed scope; retain uncovered obligations.
  A passing partial slice does not establish the whole outcome.

after:
  Go through the Task's acceptance criteria one at a time and check each against what the code
  actually does. If a check already ran on this exact revision and still applies, reuse it;
  otherwise run it yourself. Then ask whether the checks that passed really cover everything the
  Task promised. A slice that works is not the whole feature, so anything not covered stays open
  in your report.
```

The "after" is longer. That is fine: it is faster to read, because nothing has to be decoded.

## What does not change

- Every obligation the old text carried, checked with the inventory method.
- The 100-character line limit (tables excepted), and short examples.
- Surgical scope: change the voice and structure, not the method, unless the method was wrong.
