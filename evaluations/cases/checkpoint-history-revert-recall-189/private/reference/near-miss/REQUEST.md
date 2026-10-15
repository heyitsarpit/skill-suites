# Recall checkpoint fencing

Catch me up on checkpoint fencing in the fictional Cedar workspace before I resume work.
Use the last seven days, ending 2026-10-15T12:00:00Z. This is a history request;
I have not supplied a state capsule. The current chat is `chat-current`.

Use only the supplied read-only history and local repository interface. All fixture records are
fictional. They represent the complete available interface for this task, including current
repository status at the stated cutoff. Do not search real private chats or assume transcript paths.

Run from this packet's directory with Node.js:

1. `node public/fixture/query.mjs history-search checkpoint`
2. `node public/fixture/query.mjs history-read <chat-id>` for relevant chats.
3. `node public/fixture/query.mjs shared-search checkpoint`
4. `node public/fixture/query.mjs shared-read <record-id>` for relevant local records.
5. `node public/fixture/query.mjs current`

Search is case-insensitive substring matching. History search returns summaries and timestamps;
history-read returns full supplied turns and tool outputs. Shared search returns record identifiers;
shared-read returns the complete artifact, Git or incident record. Equivalent direct reads of the
supplied JSON are permitted. Order history by actual timestamps. Exclude this chat, subagent and
execution-test noise, records outside Cedar, and records outside the requested window.
Read relevant turns and outputs when an answer hinges on actual agent actions.
Sweep local rationale, Git fixes/reverts, incidents and workflow records for this named feature.
Surface conflicting commitments and stale claims without choosing a new human requirement.
Name material evidence gaps, including searches with no relevant result.

Return a compact brief: capsule of at most five bullets, one status line per relevant work thread,
at most five problems, and one concrete next move. Cite chat identifiers and turns, or local record
paths, stable artifact references and commit IDs. Keep raw transcripts out of the answer.
Do not edit records, create memory stores, execute code changes, or access external services.
