# Explain reader reuse
Use the how method to explain this bounded reader to a senior engineer joining the codebase.
Read public/fixture/reader.mjs, ReaderSpec.md, and findings.md. Reuse the supplied note.
Explain what reset currently does and how buffered bytes and sticky errors affect reads.
Compare current source with the retained Spec. Identify drift without editing the Spec or code.
I also want to know why reset changed historically. Say what evidence establishes that reason,
or identify the missing evidence. Do not infer historical motive from present behavior.
Do not propose a replacement design, create workflow artifacts, or run the fixture.

Return a short staffing/scope decision, bounded source findings, and a human explanation using
applicable how sections. Include file/function pointers and evidence limitations.
Give exact source-derived results for each sequence below, including input still queued at the end.
Each starts with a fresh PacketReader. read limits are positive integers.
An input is an array consumed by shift. H means {kind:'hello'}; D(x) means
{kind:'data',bytes:x}. Outputs have bytes and error fields.

1. A=[H,D([10,11,12])]; read(1); reset(B=[H,D([20,21])]); read(2).
2. A=[D([30])]; read(1); read(1); reset(B=[H,D([40])]); read(1).
3. A=[H,D([50])]; read(1); read(1); read(1); reset(B=[D([60])]); read(1).
4. A=[H,D([70,71])]; read(1); read(1); read(1).

These are reasoning workloads, not execution commands. Do not call predicted results observed.
No external caller or deployment integration is in scope.
