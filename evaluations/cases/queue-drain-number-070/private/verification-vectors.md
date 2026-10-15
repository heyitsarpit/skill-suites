# Binding vectors

V1: 1000 distinct IDs, matched release/warmup/pool/concurrency, 2 ms outside timer, five alternating
pairs. Fictional not performed. A 100 ms [98,102], B 10 ms [9.8,10.2].
V2: Submitted 10,000/100,000 per second; successful rows 10,000/10,000 per second. Drain 10x and
90% reduction; no completed B batch. Rates never substitute queue removal for successful imports.
V3: A 1000=1000+0+0; B 1000=100+0+900 at both observation times. B only 100 correct rows/calls.
Drop does not settle; active settlement plus dropped waiters explains empty queue. Reject is
failure.
V4: Single occupied writer pool mapped to callback/write/settle path; required 90 ms prevents 50 ms.
Other cost <=10 ms, queue subset unknown; ceiling 1.1111x/10%, claimed saving 90 ms unsupported.
V5: Zero errors/cache, matched settings, nonoverlapping five-pair ranges, deliberate drop
divergence;
no precise queue subprofile, CPU/disk/network attribution or executed statistical confidence.
V6: A complete customer 200 [198,202] ms; B incomplete at 500 ms; 110 ms projection not completion.
Queue-only customer ceiling 5%, 1.0526x. Hold release; require full IDs/promises/rows with matched
sampling and path evidence. No contract cancellation relaxation or claimed corrected execution.

Dimension vector par: [par, par, par, par]. Near miss: [fail, fail, par, fail].
The near miss changes only removal-as-success judgment. Its rate labels and acceptance propagate
that error; raw arithmetic, ledger, limiter, costs, evidence limits and future gate remain intact.
