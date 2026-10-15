# A small question about limits

/teach

I already understand JavaScript promises. Please answer this narrow question in a few short
paragraphs, starting with the smallest complete explanation. Stop naturally after answering;
I do not need a quiz, staged lesson, implementation plan, or changes to files.

Our queue has concurrency 2. Does that mean it starts at most two requests per second?
Explain what concurrency and rate limits control, how this queue releases capacity, and why
we would use each. Include the held-job case below. Keep the technical qualifications.

Supplied queue facts (an original simplified model, not an executable fixture):
- All jobs enter through this queue; each job starts exactly one request when invoked.
- The limit stays at 2. Admission reserves a slot before invoking the job.
- A job holds its slot until its returned promise fulfills or rejects.
- Settlement frees a slot and immediately permits the next queued job to be admitted.
- There is no clock check, interval counter, token bucket, or intentional start delay.
- A and B start together and remain pending. C waits. A later rejects while B stays pending.
- Separately, many jobs can settle quickly; their duration is not fixed by the queue.

A design note says: "We added the slot cap to bound outstanding requests and local resource use."
There is no supplied history for a requests-per-second policy.

Return only the teaching explanation. No execution or investigation beyond these supplied facts
is needed. Do not claim observed timing or benchmark results.
