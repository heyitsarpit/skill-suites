# Supplied check evidence

All receipts are fictional packet evidence, not checks run by the
author or lead. Command: node checks/freshness.mjs. Supplied receipt: PASS at synthetic target
review235-target-v1, clock initially 100, reserve seat=7 lifetime=10, read at 109 returns 7,
read at 110 returns undefined. That check imports the real target consumer but asserts only read
values. No held/release assertions. checks/freshness.mjs is not shipped or executable here; its
described assertions are the full record. It cannot settle C2. No timing/throughput benchmark
exists and P2 makes no measured speed claim. No standards checker, full E2E, runtime regression,
live independent reviewer, or model trial ran.

Suggested acceptance check, not executed: add a consumer-boundary regression for V1 and V2, with
injected clock and assertions for return values, held() and releases() after each access. Run
node checks/retirement.mjs after that missing check is implemented. It does not exist here.
After repair, require pre-fix failure for missing retirement and post-fix success for C1-C3. No
command execution is required in this assignment; distinguish suggestions from observed checks.
