# Pause with a resume checkpoint

Stop at a safe boundary and leave enough durable state for a cold-start coworker to continue.
Use this for an explicit pause or a required handoff. A request to keep going is not a pause.

## Stop work

1. Stop dispatching new work. Ask each worker to finish its current atomic step or back out only
   that step's owned changes. Stop owned workers through supported controls and collect their
   completed outputs and partial state. Isolate any writer that cannot stop before releasing its
   scope, and record workers or external jobs that could not stop. Do not interrupt unrelated work.

## Preserve resources

2. Each owner saves its edits and evidence. Inspect branch, revision, worktree, staged and
   unstaged state, and relevant untracked files. Preserve partial results and mark which parts are
   verified. Do not commit, push, publish, or discard work to make the tree look clean.

## Record the checkpoint

3. Apply `policy-records` to material outstanding work. Update the owning Task through its
   procedure, or an existing supporting note when no Task exists. When the work has a roadmap,
   also record the first resume action in its progress file. Keep substantial notes in
   `workflow/reference/` or the project's existing location.
4. Record intent, the current authority boundary, decisions, exact state, completed checks and
   conditions, unresolved issues, resource ownership, evidence paths, the first resume action, and
   the remaining budget. Link prior records instead of copying them. Keep the checkpoint durable and
   reachable; state any persistence limit.

## Hand back

5. Account for every attempt as finished or explicitly handed off. Return the stop boundary, the
   checkpoint path, saved versus unsaved state, remaining worker status, the pending gate, and the
   first resume action. On resumption, use `catch-up` to recover state, and check consequential
   claims before accepting delayed outputs.

A checkpoint records a stop, not completion or acceptance. Stale evidence stays stale after a pause.
