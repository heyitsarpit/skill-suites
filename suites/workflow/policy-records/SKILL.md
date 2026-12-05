---
name: policy-records
description: >-
  What each workflow record is for and what belongs in it. The Plan is the project's
  Architecture Decision Record (ADR); Specs hold behavioral contracts; Epics hold large work, its
  loop and its notes; Tasks hold bounded work and evidence; Markdown records (proposals, reviews,
  question lists, conventions, pages) hold working material with a kind, a name and a status.
  Owns the syntax every record shares: Markdown frontmatter, inline tags for decisions, deferrals
  and questions, and the Refs: commit trailer. Apply whenever you create or change a record,
  commit, or when a finding changes recorded intent.
metadata:
  kind: policy
  applies: [policy-writing]
---

# Records

Records are what survives the session. Use the table below to choose where a decision, contract,
finding, or draft belongs. They are not a memory dump or a transcript.

| Record | It is | Lifetime | Written by |
|---|---|---|---|
| Plan | The project's ADR | The project | `to-plan` |
| Spec | A behavioral contract | The module | `to-spec` |
| Epic | A large piece of work: its contract, its phases and Tasks, its loop, its notes | Until closed | skill:to-epic, skill:build-a-loop |
| Task | A unit of work and its evidence | Until done | `to-task` |
| Markdown record | Working material with a kind, a name and a status | Its kind's lifecycle | Its author |

- **Plan:** context, outcomes, decisions with their reasons, verification, constraints, questions.
- **Spec:** requirements, invariants, and test obligations.
- **Epic:** its contract (goal, stages and gates, scope, authority, limits, glossary), written by
  skill:to-epic; its phases, one file each; its loop fields (`skill`, `run`, `instructions`,
  `cadence`, `stops`), written by skill:build-a-loop; and its notes, in `log.task` beside the Epic
  file. Notes are append-only history: approvals, rulings, decisions, stops and events. A correction
  is a new note linking the old one. A decision links the Plan or Spec items it governs, so
  `wk brief` shows it to the lead building them. A dangling link in the log is a warning,
  since history may point at a removed item.
- **Task:** scope, acceptance criteria, findings, and evidence. `to-task` creates Tasks; the
  procedure doing the work (`execute-task`, `hillclimb`) updates them.
- **Markdown record:** a `.md` file under `wiki/` with frontmatter: proposals, reviews, question
  lists, deferred items, conventions and pages. Options, research, drafts and worked examples
  live here; [Markdown records](#markdown-records) says how.

`wk` supplies file mechanics; it does not choose what to record.

## The Plan is the ADR

A Plan and an Architecture Decision Record are the same thing. The Plan is where the project's
architecture decisions live, for the whole life of the project, so that someone joining later can
learn what was decided, why, and what it costs. There is no separate ADR file.

Its parts map to an ADR:

| ADR part | Plan field |
|---|---|
| Context | `goal`: the problem, the consumer, and why the work matters |
| Decision | each `decisions` entry's title: the choice, stated as a fact |
| Rationale | the entry's body: why this choice wins |
| Consequences | the entry's body: what it commits the project to, what it costs |
| Alternatives | the entry's body: what was rejected and why |
| Status | the entry's tag: `open` (a question), `decided: agent` or `decided: user`, or superseded |

Every accepted decision says **what** was chosen and **why**. Add consequences and rejected
alternatives when they would change how someone reads or revisits the decision. A decision with
only a title is incomplete. Outcomes say what must work; Verification says how to show it works.

A Plan reads as the current state of the project's decisions. It is never a log of the discussion
that produced them: no "User answer, round N", no "working record of the discussion", no
chronology. Record the reasons the discussion surfaced, then let the discussion go.

## Markdown records

Every `.md` file under `wiki/` is read by `wk`: its links are resolved anywhere in the prose, as in
`.plan` and `.task` files, and code spans and fences are not links. A file with frontmatter is a
**Markdown record**: it has a kind, a name and, for most kinds, a status. Proposals, reviews,
question lists, deferred items, conventions and pages are Markdown records. They hold working
material; the Plan and Specs stay the authority once their decisions are merged.

```md
---
proposal rules
status merged 2026-11-20 [@plan.Rules, @task.V3.T106]
    accepted user 2026-11-20
    proposed 2026-11-19
supersedes @proposal.rules-cohesion
description Drafts 23 edits to 9 Workflow skill files for the 2026-11-23 wk, description, status and commit changes.
---
# Rules on machines
```

- **Frontmatter holds metadata only,** in project-wiki syntax: the first line `<kind> <name>`; then
  `status <value> [<judge>] <date> [<links>]`, the current status, with earlier steps indented
  under it, newest first; then `supersedes <link>` when it replaces another record; then
  `description <text>`, one line saying what the record decides or asks (set it with
  `wk edit @<kind>.<name> --set description=TEXT`). Every proposal has one, written when it is
  created. The title is the H1, never repeated in the frontmatter.
- **Kinds** are the project's own, declared in `wiki/config.json` with each kind's status list:
  `"kinds": { "proposal": { "status": ["draft", "proposed", ...] }, "convention": {} }`. A kind
  with no list is a living document: no lifecycle and no `status` line. A kind never takes the name
  of a built-in record (`plan`, `epic`, `phase`, `task`, `spec`, `log`).
- **Names** are unique within a kind, and the link is `@<kind>.<name>`: `@proposal.rules`,
  `@convention.fixtures`. A heading or tagged item is `@proposal.rules#two-rule-kinds`, or
  `@#two-rule-kinds` in the same file; a bare `#word` is prose, never a link. Link a record by its
  name, never by its path.
- **File names:** a record of a point in time (proposal, review, question list) is named
  `YYYY-MM-DD-<slug>.md`, so a folder sorts by date; a living document is undated. The file name
  never appears in a link, so a file can move freely.
- **Judge:** `user` or `agent <role>`. It is omitted where nobody decided (`proposed`);
  `merged` names its judge.
- **Changing status:** write the new step on the `status` line and move the old one down, or run
  `wk edit @<kind>.<name> --status <value> [--by JUDGE] [--into LINK]`, in the same commit as the
  change that earns it (a ruling, a merge; for example `--status merged --by user --into
  @plan.Rules`). A stale status is a defect: `STATUS_DRIFT`, `STATUS_ITEMS_MISMATCH`. Git keeps
  every version.
- **Never let a Markdown record quietly become the contract.** If behaviour must hold, it belongs
  in a Spec; a decision that governs the project belongs in the Plan.

The default kinds and their statuses, which a project may change in `wiki/config.json`:

| Kind | Statuses |
|---|---|
| `proposal` | `draft`, `proposed`, `accepted`, `partial`, `rejected`, `superseded`, `merged`, `withdrawn` |
| `review` | `open`, `resolved` |
| `questions` | `open`, `answered` |
| `revisit`, `convention`, `page` | none: living documents |

### Deleting absorbed records

A `merged` or `rejected` proposal is deleted, and the record that absorbed it names the last commit
that holds it. A `superseded` proposal stays as prior art until its successor is `merged` or
`rejected`, then goes with it. A `resolved` review goes once its findings are fixed or are Tasks.
Delete only within your authority; otherwise list the files for the user. Epic notes, Task
comments, Plans and Specs are never deleted this way.

## Tags

Decisions, deferrals and questions are inline tags, placed right after the heading or bold lead
term of the point they are about:

```text
[<verb>: <judge>? <YYYY-MM-DD>(; <detail>)?]
```

```md
- **Two rule kinds** [decided: user 2026-11-20]: `invariants` and `turns`.
**Retry GET only** [decided: agent builder 2026-11-09]. Why: retrying a POST can charge twice.
Reverse: retry every request again, and drop the idempotency check.
## Bulk starts [deferred: user 2026-10-30]. Reopen if: a real app selects many rows.
1. **Names:** `ring` or `entry`? [open: 2026-11-18; recommend A]
```

- **Verbs:** `proposed`, `decided`, `accepted`, `rejected`, `deferred`, `reopened`, `answered`,
  `dropped`, `open`. `open` and `proposed` may omit the judge.
- **Detail** after `;` runs to the closing `]`: on `open`, `recommend <answer>`; on `answered`, the
  answer; links anywhere.
- **Required labels,** in the item's paragraph: `Why:` and `Reverse:` on a `decided` tag whose
  judge is an agent; `Reopen if:` on `deferred`; the answer on `answered`. A user's decision needs
  neither: the text after the tag is the option the user chose, or the user's own words quoted as
  written.
- **The item** is the heading or bold lead term on the line that holds the tag; the tag may sit
  anywhere on that first line. A tag with neither, or in a table row, is an error, and one item
  holds one tag. A tag on a heading covers its section down to the next heading of the same or a
  higher level, and items under it inherit it unless they carry their own. Its address is that
  heading's or term's slug (Unicode letters and digits kept), unique within the file.
- **The item's paragraph,** where labels and links count, runs from the tag's line through its list
  item, with continuation lines, nested sub-bullets and indented fences. A heading item's
  paragraph is the heading and the first paragraph under it.
- **In `.log` and `.task` prose** the item is the note or comment that holds the tag, so no lead
  term is needed; a note or comment holds at most one tag:

  ```text
  note 2026-11-09T04:02:00Z
      [decided: agent builder 2026-11-09] Retry idempotent GET requests only (@task.<EPIC>.T7).
      Why: retrying a POST can charge twice; evidence in the Task's comments.
      Reverse: retry every request again, and drop the idempotency check.
  ```

- **Parsing:** a tag counts only when `[` is followed by a known verb and `:`, it holds an ISO
  date, no `(` follows the `]`, and it is outside code spans and fences.
- **A change is an edit in place:** `open` becomes `answered`, `proposed` becomes `decided`, on the
  same line; git keeps what it was.
- Records written before tags use the lead-in `Decision (<agent|user>, <date>):` with `Why:` and
  `Reverse:`; read it as the same decision until `wk migrate docs` converts it.

## Decisions and settled intent

Every recorded decision names who made it, with a `decided` tag.

- **A user's decision** quotes the user's words.
- **An agent's decision** carries `Why:` and `Reverse:`. Use it when coding, review, or
  exploration leads an agent to change recorded intent: a Spec guarantee, especially an invariant,
  and the rarer change to Plan direction or decisions. Routine Spec details that elaborate an
  accepted guarantee, and ordinary Task edits, need none; a new guarantee or changed acceptance
  criteria do.
- **Where it goes:** next to the text it governs in the record, or in an Epic note that links that
  text.
- The judge separates an agent's decisions from the user's at a glance. Never credit the user with
  an agent's decision.
- Work continues within agreed intent after an agent's decision; nothing waits for the user to
  read it, and no field tracks whether the user has. A close review finds them with
  `wk agenda --decisions` (or `wk status --decisions`); a plain `wk agenda` leaves them out.
- An agent's decision does not override explicit human commitments, and later agents must not
  treat it as the user's: it stays open to a better solution, and the user may overturn it at any
  time.
- When the user rules on it, replace the tag with the user's own decision. Choices the user has
  not decided stay `open`, not decided.
- **Never reword or retag a user's decision** without a new decision from the user. `wk edit`
  refuses to retag a `decided: user` item unless `--by user`, and `wk lint` warns when its text
  changed since the commit that set its tag.

## Commits

Commit only on the user's explicit request (skill:policy-authority), with explicit paths:
`git commit -- <paths>`. In a checkout shared by several agents a plain `git commit` takes every
staged path, other agents' work included. The message uses git's own trailers:

```text
<area>: <summary>

<Why the change, in one to three lines, when the summary does not say it.>

Refs: @proposal.rules @plan.Rules @task.V3.T106
```

- **Subject:** `<area>: <summary>`; the areas are listed in `wiki/config.json` (`"areas": [...]`),
  such as an Epic id, `Proposal`, `Wiki` or `Skills`.
- **`Refs:`** lists every record the commit touches, so `wk show` puts the commit in that record's
  timeline. Keep the project's other trailers (`Co-Authored-By:`) after it.
- **Commits never hold state.** Status and decisions live in the files, where they can be reviewed
  before a commit; a commit only says what it touched.

## Reconcile records

Apply when a finding changes a consequential commitment, exposes a conflict, invalidates
relied-on evidence, or leaves material work unresolved for the next coworker. Routine activity and
direct explanations do not need recording merely because they occurred.

1. **Read the relevant commitments and prior evidence.** Verify material historical claims against
   current code and conditions; records may be stale or incomplete.
2. **Compare before recording.** Separate an implementation defect from a missing contract, stale
   mechanism, or changed decision. Separate facts, hypotheses, proposals, and agreed changes.
   Surface conflicts; changes to agreed outcomes, guarantees, or acceptance criteria need the user's
   decision.
3. **Route each change to its owner.** Use the table above, preserve stable IDs, and reference
   commitments rather than copying them. The procedure that owns the record reconciles findings
   (`to-plan`, `to-spec`, `to-task`, or the procedure doing the work), within your assigned scope.
   If several agents must edit the same record, have them write one at a time.
4. **Keep the useful remainder.** Record only material reasoning, evidence and its limits, or open
   work that belongs in that record. Preserve reasons for reversals and invalidate affected
   evidence. Do not repeat the conversation, routine steps, or another record's contents.

Records still grow. When one passes its size limit, or at a phase's close-out, shorten it with
skill:compact-records, which replays each entry against its sources rather than summarising it.

A root cause is evidence, not automatically an invariant. If code violates an existing guarantee,
repair enforcement. If a consequential guarantee is missing, propose the property and its
authority through `to-spec`. Updating a mechanism never authorizes weakening the guarantee.

Missing records do not force the full workflow for a small repair or direct explanation. Surface
material findings when record edits are outside your assignment. Project findings stay in project
records; only reusable working-method lessons go to `reflect`.
