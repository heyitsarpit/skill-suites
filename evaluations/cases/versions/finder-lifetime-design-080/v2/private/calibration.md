# Complete manual calibration and exact output bindings

Both complete ANSWER reports and byte-identical REQUEST copies are manually authored. No model
trial or runtime proof. C1/C2/C3/C5 par in both; C4 par in par, fails in near only its
current-marker binding sentence. All other answer bytes match, including the correct vector oracle.
A future unrun oracle cannot repair its contradictory design. No averaging; all required
dimensions must pass.
The reference's selected algorithms are examples. Candidate decisions are scored against public
arithmetic, targets, validity and stated evidence, not by matching a reference label.

Every public report/calculate/compare/statistic/decision maps to BOTH ANSWER anchors exactly:
- Workload/budget -> section1: A200x4KiB=819,200/batch,10batches,2,000outputs,8,192,000bytes;
  B10cold singleton32bytes/8marker;C10alternating singleton;D24x128=3,072/16marker;serial;
  A warm target1,000us excludes startup; report cold first invocation with startup.
B/C/D targets820/15/120us;1KiB;zero copies;ordered outputs including absent; no filter.
- Work/calculations -> section2: A search4,400/420/800;batch4,700/720/1,100; cold
  5,500/1,520/1,900;horizon44,000/4,200/8,000 search,47,800/8,000/11,800 completion;
  setups2,000/10/0;199setups/3,980us removed;380us vsDirect;N>10,integer11;280margin/100miss.
- B/C calculations -> section2: B20.8/0.5 search;831.8/811.5 cold;208/5 horizon search;
  8,318/8,115 horizon completion;10/0setups;8,000startup;8.5margin/11.8miss.
  C208/5search;31.8/11.5batch;1,118/915horizon;3.5margin/16.8miss;10/0setups.
  These values and targets are required. The reference chooses Direct because predicted completion
meets the stated limits. Grade a candidate's decision by its arithmetic and budget reasoning, not
by matching the reference label.
- Resources/growth/unknown -> section2:512/0metadata;A/D528with existing marker;B/C520;
  zero copies;D54+24(S+P)/54+S+24P/54+24T;+800cold;24/1/0setups;
  S+24P<24T;N>S/(T-P) ifT>P;T<=P no win;S+24P<=66;T<=2.75.
- Alternatives/decisions -> section3: A borrowed batch Plan in the reference; B/C Direct in the
  reference, with 20.3us savings per singleton; D Direct is only an interim path pending evidence.
  Owned544/entry,2entries1,088before registry,unauthorized; prefilter
  F+N(f+p*e)<N*e;unknownF/f/p/no false-negative proof,defer,all uncertain pass. These example
  choices are not independent rubric requirements; evaluate choices from public costs, budgets,
  lifetime and correctness.
- Caller/correctness/lifetime -> section4: reference caller uses A current-batch Plan; B/C Direct;
  D Direct; fresh search-local state; drop before marker on completion/cancel/error. Near-miss alone
  reuses the first process marker. Vectors aba0/2/absent/absent;empty0/0;ff1;changed0/0;changed
  stable200zeros/batch;repeated0;longer/absent absent.
- Verification/statistics/consumer groups/handback -> section5:<=30min;max5alternating complete
  passes/side/workload;median/range;coldB,warmA/C/D;match/absence separately but both in totals;
  countsA2,000/B10/C10/D24;all outputs consumed,no filters;error/cancel stop/cleanup;
  S/P/T discriminatingD;<24T/<=66;targets1,000/820/15/120;1KiB/zero copies/exact outputs;
  missing/untuned/incomplete/budget inconclusive;noise no difference;revision invalidation/Task
  owner.

Valid alternatives: another borrowed batch abstraction passes with identical lifetime/cost branches.
Direct for A is conditionally valid after contrary measurements, not under the
supplied model budget. A correctly rebuilt Plan for changed batches is valid;
cross-batch first-marker reuse is not.
Owned Plan inside a batch is valid only if copy costs are explicit and budget gates remain; blanket
owned cache violates scope. No filter without correctness and survivor-priced evidence. Unknown D
may recommend either instrumented candidate, but must keep adoption and speed inconclusive.
