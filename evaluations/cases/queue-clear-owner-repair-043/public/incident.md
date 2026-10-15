# Synthetic consumer incident and commitments
All observations below are stipulated fictional inputs. No execution or historical incident is
claimed. Code is an independently authored adaptation of a queue-lifetime problem.

Export owner: rejectWaiting=true is already approved. Legacy users require false as the default.
Thumbnail owner: its backlog contains {work, resolve, reject} records from returned promises;
clearThumbnailBacklog is its public administrative clear. Its desired settlement policy has not
been agreed. Do not change it or silently install the export contract there.
Retry owner: rejectRetries is already required to reject pending retries with RetryStopped.

Reproduction E1:
1. Create q=makeQueue({rejectWaiting:true}); submit A whose callback returns held promise gateA.
2. Let A enter its callback; submit B returning 'B' and C returning 'C'. Attach both fulfillment
   and rejection observers to B and C before clear. counts gives active=1, waiting=2.
3. Call q.clear(). counts gives active=1, waiting=0. Neither B nor C callback is invoked.
4. Resolve gateA with 'A'; A fulfills and counts eventually gives active=0, waiting=0.
5. B and C observers never fire: their promises remain pending. A timeout display says
   'queue empty' but export caller bookkeeping still waits on B and C.

Read the literal code and supplied ownership statements. An empty waiting array is not evidence
that caller promises settled. No active cancellation is part of this task.
