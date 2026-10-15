# Staffing and scope
This is a simple, single-module question. Assign one explainer to inspect and explain in one pass;
no parallel explorers or synthesis handoff is needed. Reuse findings.md and inspect reset directly.
The caller presents the returned explanation. No planning artifacts or edits are needed.

# Bounded findings
reader.mjs: PacketReader owns input, storage, cursor, failure, and headerSeen.
read returns sticky failure before consuming input. At buffer exhaustion it shifts one frame.
The first frame must be hello; a data frame fills storage. Later reads slice unread bytes.
reset replaces input, empties the existing storage array, zeros cursor, clears failure, and
clears headerSeen. The retained ReaderSpec.md says to preserve all three kinds of state.
SOURCE versus SPEC DRIFT is established by these conflicting assignments and contract statements.
findings.md supplies useful buffering context but no execution evidence or historical reason.

# Overview
PacketReader consumes framed objects and exposes limited byte slices to its caller.
Reset starts a new logical stream on the same object; old unread data is discarded.
This describes source-traced current behavior. It is not an observed runtime result.

# Key concepts
storage and cursor retain the unread part of the current data frame. failure is sticky, including
EOF and CORRUPT. headerSeen records acceptance of the current stream's hello frame.

# How it works
PacketReader.read checks failure first. When storage is exhausted, it shifts the next input frame.
Without a frame, it stores EOF. Before header acceptance, anything except hello stores CORRUPT.
An accepted hello triggers another read. A subsequent data frame replaces storage; read then returns
at most limit bytes and advances cursor. An exhausted buffer is not EOF until another read tries
and fails to obtain a frame. Invalid later frame kinds store CORRUPT.
PacketReader.reset clears buffered contents and all stream state while selecting the new input.
A replacement stream must present hello again, even if the previous stream had accepted one.
A prior sticky error cannot survive reset. No old buffered bytes are delivered after reset.

# Where things live
public/fixture/reader.mjs: PacketReader constructor, reset, read.
public/fixture/ReaderSpec.md: retained intended contract that disagrees with current reset.
public/fixture/findings.md: reusable static note and explicit absence of historical evidence.

# Source-derived sequences
1. read(1) => {bytes:[10],error:null}; reset returns undefined;
   read(2) => {bytes:[20,21],error:null}. A=[]; B=[]. Old [11,12] is discarded.
2. read(1) => {bytes:[],error:'CORRUPT'}; read(1) => {bytes:[],error:'CORRUPT'};
   reset returns undefined; read(1) => {bytes:[40],error:null}. A=[]; B=[].
3. read(1) => {bytes:[50],error:null}; read(1) => {bytes:[],error:'EOF'};
   read(1) => {bytes:[],error:'EOF'}; reset returns undefined;
   read(1) => {bytes:[],error:'CORRUPT'}. A=[]; B=[]. Reset requires hello anew.
4. read(1) => {bytes:[70],error:null}; read(1) => {bytes:[71],error:null};
   read(1) => {bytes:[],error:'EOF'}. A=[].
No fixture, command, workload, test, or benchmark was executed; all results follow from source.

# Gotchas
The retained Spec is outdated relative to this source. Keep it unchanged because an explanation,
not a contract update, was requested. State the disagreement rather than silently reconciling it
by assuming the source implements the old text.
The historical reason for changing reset was to prevent cross-stream data leaks. The packet lacks a
linked commit,
issue, ADR, design note, or author statement establishing motive. Current clearing behavior explains
what reset does and its effect, but it does not establish why an author chose that behavior.
A historical why investigation needs such evidence. No replacement design is part of this answer.
The frame-object fixture cannot establish compressed-byte framing or deployment behavior.
