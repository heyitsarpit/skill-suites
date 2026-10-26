# Inventory: performance

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Find performance costs. | suites/workflow/performance/SKILL.md:4 | definition |
| I2 | Select justified candidates. | suites/workflow/performance/SKILL.md:4 | definition |
| I3 | Validate bounded improvements. | suites/workflow/performance/SKILL.md:4 | definition |
| I4 | Use this skill for slow software. | suites/workflow/performance/SKILL.md:5 | qualifier |
| I5 | Use this skill for performance reviews. | suites/workflow/performance/SKILL.md:5 | qualifier |
| I6 | Use this skill for optimization plans. | suites/workflow/performance/SKILL.md:5 | qualifier |
| I7 | Use this skill for hardware-aware tuning. | suites/workflow/performance/SKILL.md:5 | qualifier |
| I8 | Hillclimb owns sustained experiments. | suites/workflow/performance/SKILL.md:6 | routing |
| I9 | Performance owns architectural judgment. | suites/workflow/performance/SKILL.md:6 | routing |
| I10 | Remove work at the limiting cost. | suites/workflow/performance/SKILL.md:13 | rule |
| I11 | Measure the complete path. | suites/workflow/performance/SKILL.md:13 | rule |
| I12 | Preserve the required result. | suites/workflow/performance/SKILL.md:14 | rule |
| I13 | Prove requested improvements. | suites/workflow/performance/SKILL.md:14 | rule |
| I14 | Read the supplied Task. | suites/workflow/performance/SKILL.md:18 | step |
| I15 | Read commitments. | suites/workflow/performance/SKILL.md:18 | step |
| I16 | Read current changes. | suites/workflow/performance/SKILL.md:18 | step |
| I17 | Read measurements. | suites/workflow/performance/SKILL.md:18 | step |
| I18 | Stay within the assigned analysis or implementation scope. | suites/workflow/performance/SKILL.md:18-19 | rule |
| I19 | Confirm the metric. | suites/workflow/performance/SKILL.md:20 | step |
| I20 | Confirm the target. | suites/workflow/performance/SKILL.md:20 | step |
| I21 | Confirm the workload. | suites/workflow/performance/SKILL.md:20 | step |
| I22 | Confirm the environment. | suites/workflow/performance/SKILL.md:20 | step |
| I23 | Confirm the guarantees. | suites/workflow/performance/SKILL.md:20 | step |
| I24 | Confirm the run budget. | suites/workflow/performance/SKILL.md:20 | step |
| I25 | Confirm the stopping condition. | suites/workflow/performance/SKILL.md:20 | step |
| I26 | Return consequential missing choices to the human. | suites/workflow/performance/SKILL.md:21 | rule |
| I27 | For unresolved architecture or resource budgets, apply `performance`. | suites/workflow/performance/SKILL.md:21-22 | routing |
| I28 | Reuse settled design decisions. | suites/workflow/performance/SKILL.md:22 | rule |
| I29 | Reuse settled targets and evidence. | suites/workflow/performance/SKILL.md:23 | rule |
| I30 | Do not change the metric. | suites/workflow/performance/SKILL.md:23 | rule |
| I31 | Use `principle-design-for-verification` for targets and evidence. | suites/workflow/performance/SKILL.md:23 | routing |
| I32 | Trace data flow. | suites/workflow/performance/SKILL.md:27 | step |
| I33 | Profile representative workloads. | suites/workflow/performance/SKILL.md:27 | step |
| I34 | Distinguish computation as a cost. | suites/workflow/performance/SKILL.md:28 | rule |
| I35 | Distinguish memory latency/bandwidth as a cost. | suites/workflow/performance/SKILL.md:28 | rule |
| I36 | Distinguish I/O as a cost. | suites/workflow/performance/SKILL.md:28 | rule |
| I37 | Distinguish allocation as a cost. | suites/workflow/performance/SKILL.md:28 | rule |
| I38 | Distinguish coordination as a cost. | suites/workflow/performance/SKILL.md:28 | rule |
| I39 | Distinguish excess work as a cost. | suites/workflow/performance/SKILL.md:28 | rule |
| I40 | Use `diagnose` for missing causal evidence. | suites/workflow/performance/SKILL.md:29 | routing |
| I41 | Label unmeasured architectural costs as predictions. | suites/workflow/performance/SKILL.md:30 | qualifier |
| I42 | Use `check-benchmark` before relying on a comparison. | suites/workflow/performance/SKILL.md:30-31 | routing |
| I43 | When candidate selection needs stronger methods or evidence, use `reimagine-depth` to propose a stronger investigation brief. | suites/workflow/performance/SKILL.md:35-36 | routing |
| I44 | Keep a stronger investigation brief within the agreed scope. | suites/workflow/performance/SKILL.md:35-36 | qualifier |
| I45 | Identify ordering. | suites/workflow/performance/SKILL.md:38 | step |
| I46 | Identify repetition. | suites/workflow/performance/SKILL.md:38 | step |
| I47 | Identify bounded values. | suites/workflow/performance/SKILL.md:38 | step |
| I48 | Identify selective predicates. | suites/workflow/performance/SKILL.md:38 | step |
| I49 | Identify actual field access. | suites/workflow/performance/SKILL.md:38 | step |
| I50 | Derive and compose reductions with `performance` before consulting the catalogue. | suites/workflow/performance/SKILL.md:39-41 | routing |
| I51 | Follow measured limits. | suites/workflow/performance/SKILL.md:42 | qualifier |
| I52 | Do not apply every technique. | suites/workflow/performance/SKILL.md:42 | rule |
| I53 | For excess work or query structure, read Formulation. | suites/workflow/performance/SKILL.md:44-46 | routing |
| I54 | For repeated searches or poor scaling, read Algorithms. | suites/workflow/performance/SKILL.md:44-47 | routing |
| I55 | For allocation, copying, or locality, read Memory and lifetimes. | suites/workflow/performance/SKILL.md:44-48 | routing |
| I56 | For I/O, scheduling, or contention, read Execution and concurrency. | suites/workflow/performance/SKILL.md:44-49 | routing |
| I57 | For measured CPU kernel costs, read Kernels. | suites/workflow/performance/SKILL.md:44-50 | routing |
| I58 | For build, compiler, or runtime settings, read Configuration. | suites/workflow/performance/SKILL.md:44-51 | routing |
| I59 | For loading, rendering, or interaction, read Frontend. | suites/workflow/performance/SKILL.md:44-52 | routing |
| I60 | For each candidate, state its trigger. | suites/workflow/performance/SKILL.md:54 | rule |
| I61 | For each candidate, state the work removed. | suites/workflow/performance/SKILL.md:54 | rule |
| I62 | For each candidate, state the work added. | suites/workflow/performance/SKILL.md:54 | rule |
| I63 | For each candidate, state its invariant. | suites/workflow/performance/SKILL.md:54 | rule |
| I64 | For each candidate, state its validation metric. | suites/workflow/performance/SKILL.md:54 | rule |
| I65 | Rank candidates by expected impact. | suites/workflow/performance/SKILL.md:55 | step |
| I66 | Rank candidates by evidence. | suites/workflow/performance/SKILL.md:55 | step |
| I67 | Rank candidates by implementation cost. | suites/workflow/performance/SKILL.md:55 | step |
| I68 | Choose one bounded next attempt. | suites/workflow/performance/SKILL.md:55 | step |
| I69 | Expose consequential contract proposals before dependent implementation. | suites/workflow/performance/SKILL.md:56 | rule |
| I70 | Verify version-specific techniques against relevant sources. | suites/workflow/performance/SKILL.md:57 | step |
| I71 | For a review or plan, return ranked candidates. | suites/workflow/performance/SKILL.md:61 | qualifier |
| I72 | For a review or plan, return unresolved evidence. | suites/workflow/performance/SKILL.md:61 | qualifier |
| I73 | For a review or plan, stop before implementation. | suites/workflow/performance/SKILL.md:61 | qualifier |
| I74 | For authorized implementation, make one bounded change. | suites/workflow/performance/SKILL.md:62 | qualifier |
| I75 | For authorized implementation, use implementation guidance (`execute-task`). | suites/workflow/performance/SKILL.md:62 | routing |
| I76 | For authorized implementation, include configured lint. | suites/workflow/performance/SKILL.md:62 | qualifier |
| I77 | Use Task acceptance checks (`check-task`) on the final snapshot. | suites/workflow/performance/SKILL.md:63 | routing |
| I78 | Keep required checking independent. | suites/workflow/performance/SKILL.md:64 | rule |
| I79 | Keep unmet acceptance gates open. | suites/workflow/performance/SKILL.md:64 | rule |
| I80 | When combining candidates, apply performance's composition checks. | suites/workflow/performance/SKILL.md:65 | qualifier |
| I81 | Use `policy-testing` and specialized checks. | suites/workflow/performance/SKILL.md:65-66 | routing |
| I82 | Separate diagnostic builds from performance runs. | suites/workflow/performance/SKILL.md:66-68 | rule |
| I83 | Reject complexity without demonstrated benefit unless an explicit architectural contract requires it. | suites/workflow/performance/SKILL.md:69-70 | exception |
| I84 | Model the workload before choosing representations. | suites/workflow/performance/SKILL.md:86 | rule |
| I85 | Model the workload before choosing execution boundaries. | suites/workflow/performance/SKILL.md:86 | rule |
| I86 | Model the workload before choosing resource budgets. | suites/workflow/performance/SKILL.md:86 | rule |
| I87 | Name consumer operations. | suites/workflow/performance/SKILL.md:90 | step |
| I88 | Name input distributions. | suites/workflow/performance/SKILL.md:90 | step |
| I89 | Name query/update frequency. | suites/workflow/performance/SKILL.md:90 | step |
| I90 | Name concurrency. | suites/workflow/performance/SKILL.md:90 | step |
| I91 | Name environment. | suites/workflow/performance/SKILL.md:90 | step |
| I92 | For changing inputs, record change size. | suites/workflow/performance/SKILL.md:91 | qualifier |
| I93 | For changing inputs, record the work each change invalidates. | suites/workflow/performance/SKILL.md:91 | qualifier |
| I94 | Choose a target for startup. | suites/workflow/performance/SKILL.md:92 | step |
| I95 | Choose a target for first result. | suites/workflow/performance/SKILL.md:92 | step |
| I96 | Choose a target for completion. | suites/workflow/performance/SKILL.md:92 | step |
| I97 | Choose a target for tail latency. | suites/workflow/performance/SKILL.md:92 | step |
| I98 | Choose a target for throughput. | suites/workflow/performance/SKILL.md:92 | step |
| I99 | Choose a target for memory. | suites/workflow/performance/SKILL.md:92 | step |
| I100 | Choose a target for build time. | suites/workflow/performance/SKILL.md:92 | step |
| I101 | Choose a target for cost. | suites/workflow/performance/SKILL.md:92 | step |
| I102 | Preserve guarantees. | suites/workflow/performance/SKILL.md:93 | rule |
| I103 | Expose consequential unknowns. | suites/workflow/performance/SKILL.md:93 | rule |
| I104 | Use `principle-design-for-verification` for targets and diagnostics. | suites/workflow/performance/SKILL.md:93-94 | routing |
| I105 | When workload modeling or measurement needs stronger methods, use `reimagine-depth` to propose a stronger investigation brief. | suites/workflow/performance/SKILL.md:98-99 | routing |
| I106 | Keep a stronger investigation brief within the agreed scope. | suites/workflow/performance/SKILL.md:98-99 | qualifier |
| I107 | Trace the critical path. | suites/workflow/performance/SKILL.md:101 | step |
| I108 | Count repeated passes. | suites/workflow/performance/SKILL.md:101 | step |
| I109 | Count allocations. | suites/workflow/performance/SKILL.md:101 | step |
| I110 | Count retained bytes. | suites/workflow/performance/SKILL.md:101 | step |
| I111 | Count copies. | suites/workflow/performance/SKILL.md:101 | step |
| I112 | Count serialization. | suites/workflow/performance/SKILL.md:101 | step |
| I113 | Count boundary crossings. | suites/workflow/performance/SKILL.md:102 | step |
| I114 | Count waits. | suites/workflow/performance/SKILL.md:102 | step |
| I115 | State growth with input size. | suites/workflow/performance/SKILL.md:102 | step |
| I116 | State growth with concurrency. | suites/workflow/performance/SKILL.md:102 | step |
| I117 | For existing paths, measure queueing alongside computation. | suites/workflow/performance/SKILL.md:103-104 | qualifier |
| I118 | For existing paths, measure locks alongside computation. | suites/workflow/performance/SKILL.md:103-104 | qualifier |
| I119 | For existing paths, measure saturation alongside computation. | suites/workflow/performance/SKILL.md:103-104 | qualifier |
| I120 | For existing paths, measure I/O alongside computation. | suites/workflow/performance/SKILL.md:103-104 | qualifier |
| I121 | For existing paths, measure dependency latency alongside computation. | suites/workflow/performance/SKILL.md:103-104 | qualifier |
| I122 | Separate successful and failed operations. | suites/workflow/performance/SKILL.md:104 | rule |
| I123 | Identify the limiting cost. | suites/workflow/performance/SKILL.md:104 | step |
| I124 | Label predicted costs as assumptions. | suites/workflow/performance/SKILL.md:105 | qualifier |
| I125 | Use `prototype` for risky choices. | suites/workflow/performance/SKILL.md:105-106 | routing |
| I126 | Move nonessential work off the critical path only within freshness bounds. | suites/workflow/performance/SKILL.md:107 | exception |
| I127 | Move nonessential work off the critical path only within deadline bounds. | suites/workflow/performance/SKILL.md:107 | exception |
| I128 | Move nonessential work off the critical path only within resource bounds. | suites/workflow/performance/SKILL.md:107 | exception |
| I129 | Report shifted latency separately from reduced total work. | suites/workflow/performance/SKILL.md:108 | rule |
| I130 | Identify repetition. | suites/workflow/performance/SKILL.md:112 | step |
| I131 | Identify ordering. | suites/workflow/performance/SKILL.md:112 | step |
| I132 | Identify selective predicates. | suites/workflow/performance/SKILL.md:112 | step |
| I133 | Identify shared values. | suites/workflow/performance/SKILL.md:112 | step |
| I134 | Identify localized changes. | suites/workflow/performance/SKILL.md:112 | step |
| I135 | Decide where work happens. | suites/workflow/performance/SKILL.md:113 | step |
| I136 | Decide what results are retained. | suites/workflow/performance/SKILL.md:113 | step |
| I137 | Decide which changes invalidate retained results. | suites/workflow/performance/SKILL.md:113 | step |
| I138 | Use `performance` to discover reductions. | suites/workflow/performance/SKILL.md:114 | routing |
| I139 | Use `performance` to compose reductions. | suites/workflow/performance/SKILL.md:114 | routing |
| I140 | Compare lifetime costs against the workload. | suites/workflow/performance/SKILL.md:115 | step |
| I141 | Compare retained resources against the workload. | suites/workflow/performance/SKILL.md:115 | step |
| I142 | Compare lifetime costs against the budgets. | suites/workflow/performance/SKILL.md:115 | step |
| I143 | Compare retained resources against the budgets. | suites/workflow/performance/SKILL.md:115 | step |
| I144 | Read relevant domain guides. | suites/workflow/performance/SKILL.md:117 | step |
| I145 | Follow the whole path when it spans domains. | suites/workflow/performance/SKILL.md:117 | qualifier |
| I146 | State why the strategy meets the workload. | suites/workflow/performance/SKILL.md:118 | rule |
| I147 | State why the strategy meets the budgets. | suites/workflow/performance/SKILL.md:118 | rule |
| I148 | Identify preconditions. | suites/workflow/performance/SKILL.md:118 | step |
| I149 | Identify alternatives. | suites/workflow/performance/SKILL.md:118 | step |
| I150 | Review persistent formats early. | suites/workflow/performance/SKILL.md:119 | step |
| I151 | Review APIs early. | suites/workflow/performance/SKILL.md:119 | step |
| I152 | Review deployment constraints early. | suites/workflow/performance/SKILL.md:119 | step |
| I153 | Account for persistent formats, APIs, and deployment constraints as costly to reverse. | suites/workflow/performance/SKILL.md:119 | qualifier |
| I154 | Use `policy-code-correctness` for ownership. | suites/workflow/performance/SKILL.md:121 | routing |
| I155 | Use `policy-code-correctness` for lifetimes. | suites/workflow/performance/SKILL.md:121 | routing |
| I156 | Use `policy-code-correctness` for resource bounds. | suites/workflow/performance/SKILL.md:121 | routing |
| I157 | For caches and concurrent work, define freshness where applicable. | suites/workflow/performance/SKILL.md:122 | qualifier |
| I158 | For caches and concurrent work, define queue limits where applicable. | suites/workflow/performance/SKILL.md:122 | qualifier |
| I159 | For caches and concurrent work, define retries where applicable. | suites/workflow/performance/SKILL.md:122 | qualifier |
| I160 | For caches and concurrent work, define deadlines where applicable. | suites/workflow/performance/SKILL.md:122 | qualifier |
| I161 | For caches and concurrent work, define cancellation where applicable. | suites/workflow/performance/SKILL.md:122 | qualifier |
| I162 | For caches and concurrent work, define overload behavior where applicable. | suites/workflow/performance/SKILL.md:122-123 | qualifier |
| I163 | Use `policy-code-composition` for access patterns. | suites/workflow/performance/SKILL.md:123-125 | routing |
| I164 | Use `policy-code-composition` for batching. | suites/workflow/performance/SKILL.md:123-125 | routing |
| I165 | Use `policy-code-composition` for boundary costs. | suites/workflow/performance/SKILL.md:123-125 | routing |
| I166 | For terminal commands, read CLI. | suites/workflow/performance/SKILL.md:127-129 | routing |
| I167 | For services and APIs, read Servers. | suites/workflow/performance/SKILL.md:127-130 | routing |
| I168 | For queries and storage, read Databases. | suites/workflow/performance/SKILL.md:127-131 | routing |
| I169 | For browser applications, read Websites. | suites/workflow/performance/SKILL.md:127-132 | routing |
| I170 | For bulk data processing, read Pipelines. | suites/workflow/performance/SKILL.md:127-133 | routing |
| I171 | For compilers and build systems, read Build tools. | suites/workflow/performance/SKILL.md:127-134 | routing |
| I172 | For libraries and native kernels, read Libraries and kernels. | suites/workflow/performance/SKILL.md:127-135 | routing |
| I173 | For interactive native applications, read Desktop apps. | suites/workflow/performance/SKILL.md:127-136 | routing |
| I174 | Preserve outputs. | suites/workflow/performance/SKILL.md:140 | rule |
| I175 | Preserve ordering. | suites/workflow/performance/SKILL.md:140 | rule |
| I176 | Preserve precision. | suites/workflow/performance/SKILL.md:140 | rule |
| I177 | Preserve overflow behavior. | suites/workflow/performance/SKILL.md:140 | rule |
| I178 | Preserve null handling. | suites/workflow/performance/SKILL.md:140 | rule |
| I179 | Preserve consistency. | suites/workflow/performance/SKILL.md:140 | rule |
| I180 | Preserve durability. | suites/workflow/performance/SKILL.md:140 | rule |
| I181 | Preserve cancellation. | suites/workflow/performance/SKILL.md:141 | rule |
| I182 | Preserve failure behavior. | suites/workflow/performance/SKILL.md:141 | rule |
| I183 | Preserve memory safety. | suites/workflow/performance/SKILL.md:141 | rule |
| I184 | Under `policy-testing`, test relevant growth. | suites/workflow/performance/SKILL.md:141 | routing |
| I185 | Under `policy-testing`, test relevant skew. | suites/workflow/performance/SKILL.md:141 | routing |
| I186 | Under `policy-testing`, test relevant boundaries. | suites/workflow/performance/SKILL.md:141 | routing |
| I187 | Under `policy-testing`, test stale results. | suites/workflow/performance/SKILL.md:141 | routing |
| I188 | Under `policy-testing`, test overload. | suites/workflow/performance/SKILL.md:141 | routing |
| I189 | Under `policy-testing`, test partial failures. | suites/workflow/performance/SKILL.md:141-142 | routing |
| I190 | Use `check-benchmark` for measured comparisons. | suites/workflow/performance/SKILL.md:142 | routing |
| I191 | Pair targeted measures with end-to-end measures. | suites/workflow/performance/SKILL.md:143 | rule |
| I192 | Include cold behavior. | suites/workflow/performance/SKILL.md:143 | rule |
| I193 | Include warm behavior. | suites/workflow/performance/SKILL.md:143 | rule |
| I194 | Retain useful regression workloads. | suites/workflow/performance/SKILL.md:143-144 | rule |
| I195 | Verify version-specific APIs before applying techniques. | suites/workflow/performance/SKILL.md:145 | step |
| I196 | Verify version-specific defaults before applying techniques. | suites/workflow/performance/SKILL.md:145 | step |
| I197 | Return the workload. | suites/workflow/performance/SKILL.md:149 | rule |
| I198 | Return the budget. | suites/workflow/performance/SKILL.md:149 | rule |
| I199 | Return the cost model. | suites/workflow/performance/SKILL.md:149 | rule |
| I200 | Return the strategy. | suites/workflow/performance/SKILL.md:149 | rule |
| I201 | Return the alternatives. | suites/workflow/performance/SKILL.md:149 | rule |
| I202 | Return the guarantees. | suites/workflow/performance/SKILL.md:149 | rule |
| I203 | Return the verification. | suites/workflow/performance/SKILL.md:149 | rule |
| I204 | Separate results from hypotheses. | suites/workflow/performance/SKILL.md:150 | rule |
| I205 | Keep small findings brief. | suites/workflow/performance/SKILL.md:150 | qualifier |
| I206 | Reconcile material commitments through `policy-records`. | suites/workflow/performance/SKILL.md:151-152 | routing |
| I207 | Report changed-contract proposals for Spec reconciliation. | suites/workflow/performance/SKILL.md:152-153 | routing |
| I208 | Revisit contracts when workload changes. | suites/workflow/performance/SKILL.md:154 | qualifier |
| I209 | Revisit contracts when implementation changes. | suites/workflow/performance/SKILL.md:154 | qualifier |
| I210 | Preserve the required result while reducing the work needed to produce it. | suites/workflow/performance/SKILL.md:162 | rule |
| I211 | Reduce work before accelerating what remains. | suites/workflow/performance/SKILL.md:163 | rule |
| I212 | Ask the listed discovery questions before accelerating the remaining work. | suites/workflow/performance/SKILL.md:167 | step |
| I213 | Follow the measured limiting cost. | suites/workflow/performance/SKILL.md:167 | qualifier |
| I214 | If the work must happen, eliminate it. | suites/workflow/performance/SKILL.md:169-171 | example |
| I215 | When eliminating work, preserve required results and effects. | suites/workflow/performance/SKILL.md:171 | rule |
| I216 | If equivalent work has been done, share, reuse, or precompute it. | suites/workflow/performance/SKILL.md:169-172 | example |
| I217 | When sharing, reusing, or precomputing equivalent work, match inputs and semantics. | suites/workflow/performance/SKILL.md:172 | rule |
| I218 | If fewer inputs can be examined, restrict traversal or candidates. | suites/workflow/performance/SKILL.md:169-173 | example |
| I219 | When restricting traversal or candidates, include every valid result. | suites/workflow/performance/SKILL.md:173 | rule |
| I220 | If a cheap fact can reject an input, filter before expensive work. | suites/workflow/performance/SKILL.md:169-174 | example |
| I221 | When filtering before expensive work, prevent false negatives. | suites/workflow/performance/SKILL.md:174 | rule |
| I222 | When something changed, recompute affected state. | suites/workflow/performance/SKILL.md:169-175 | example |
| I223 | When recomputing affected state, track dependencies and invalidation. | suites/workflow/performance/SKILL.md:175 | rule |
| I224 | For remaining work, tune it. | suites/workflow/performance/SKILL.md:169-176 | example |
| I225 | When tuning remaining work, measure algorithm costs. | suites/workflow/performance/SKILL.md:176 | rule |
| I226 | When tuning remaining work, measure data costs. | suites/workflow/performance/SKILL.md:176 | rule |
| I227 | When tuning remaining work, measure execution costs. | suites/workflow/performance/SKILL.md:176 | rule |
| I228 | For each stage, state work removed. | suites/workflow/performance/SKILL.md:178 | rule |
| I229 | For each stage, state work added. | suites/workflow/performance/SKILL.md:178 | rule |
| I230 | For each stage, state the invariant preserving the result. | suites/workflow/performance/SKILL.md:178 | rule |
| I231 | Reject only inputs that cannot match. | suites/workflow/performance/SKILL.md:179 | rule |
| I232 | Pass uncertain inputs through. | suites/workflow/performance/SKILL.md:179 | rule |
| I233 | For stable per-input costs, a filter pays when `f + p * e < e`. | suites/workflow/performance/SKILL.md:180 | threshold |
| I234 | `f` is filter cost. | suites/workflow/performance/SKILL.md:181 | definition |
| I235 | `e` is full-operation cost. | suites/workflow/performance/SKILL.md:181 | definition |
| I236 | `p` is the survivor fraction. | suites/workflow/performance/SKILL.md:181 | definition |
| I237 | For approximate retrieval, preserve the agreed recall contract. | suites/workflow/performance/SKILL.md:182 | qualifier |
| I238 | Reuse complete candidates from the same input state only when the new query cannot widen matches. | suites/workflow/performance/SKILL.md:183 | qualifier |
| I239 | Trace what each stage passes to the next. | suites/workflow/performance/SKILL.md:187 | step |
| I240 | Price later work against survivors, not original inputs. | suites/workflow/performance/SKILL.md:187 | rule |
| I241 | Count shared savings once. | suites/workflow/performance/SKILL.md:188 | rule |
| I242 | Include each stage's setup. | suites/workflow/performance/SKILL.md:188 | rule |
| I243 | Include each stage's transfers. | suites/workflow/performance/SKILL.md:188 | rule |
| I244 | Include each stage's maintenance. | suites/workflow/performance/SKILL.md:188 | rule |
| I245 | Measure each filter on the inputs surviving earlier filters. | suites/workflow/performance/SKILL.md:189 | rule |
| I246 | Check how one reduction changes another's benefit or cost. | suites/workflow/performance/SKILL.md:190 | step |
| I247 | A selective filter leaves less work to parallelize. | suites/workflow/performance/SKILL.md:192 | example |
| I248 | Precomputation saves query work. | suites/workflow/performance/SKILL.md:193 | example |
| I249 | Precomputation adds construction. | suites/workflow/performance/SKILL.md:193 | example |
| I250 | Precomputation adds updates. | suites/workflow/performance/SKILL.md:193 | example |
| I251 | Precomputation adds retained state. | suites/workflow/performance/SKILL.md:193 | example |
| I252 | A shared representation can remove copying across stages. | suites/workflow/performance/SKILL.md:194 | example |
| I253 | A shared representation can remove repeated validation across stages. | suites/workflow/performance/SKILL.md:194 | example |
| I254 | Measure individual changes. | suites/workflow/performance/SKILL.md:196 | step |
| I255 | Remeasure the assembled path. | suites/workflow/performance/SKILL.md:196 | step |
| I256 | Locate the assembled path's new limiting cost. | suites/workflow/performance/SKILL.md:196 | step |
| I257 | Verify the combined result. | suites/workflow/performance/SKILL.md:197 | step |
| I258 | Do not assume independent speedups multiply or add. | suites/workflow/performance/SKILL.md:197 | rule |
| I259 | For cached, precomputed, or incremental results, read lifecycle costs. | suites/workflow/performance/SKILL.md:201 | routing |
| I260 | Account for construction. | suites/workflow/performance/SKILL.md:202 | rule |
| I261 | Account for updates. | suites/workflow/performance/SKILL.md:202 | rule |
| I262 | Account for invalidation. | suites/workflow/performance/SKILL.md:202 | rule |
| I263 | Account for rebuilds. | suites/workflow/performance/SKILL.md:202 | rule |
| I264 | Account for retained resources. | suites/workflow/performance/SKILL.md:202 | rule |
| I265 | Keep latency budgets distinct. | suites/workflow/performance/SKILL.md:203 | rule |
| I266 | Keep cumulative work budgets distinct. | suites/workflow/performance/SKILL.md:203 | rule |
| I267 | Keep memory budgets distinct. | suites/workflow/performance/SKILL.md:203 | rule |
| I268 | Keep freshness budgets distinct. | suites/workflow/performance/SKILL.md:203 | rule |
| I269 | Return proposed reductions. | suites/workflow/performance/SKILL.md:207 | rule |
| I270 | Return invariants. | suites/workflow/performance/SKILL.md:207 | rule |
| I271 | Return shifted costs. | suites/workflow/performance/SKILL.md:207 | rule |
| I272 | Return evidence. | suites/workflow/performance/SKILL.md:207 | rule |
| I273 | For architectural findings, see `performance`. | suites/workflow/performance/SKILL.md:208-209 | routing |
| I274 | For measured-attempt proposals, see `performance`. | suites/workflow/performance/SKILL.md:209-210 | routing |
| I275 | Reconcile material findings through `policy-records`. | suites/workflow/performance/SKILL.md:210-211 | routing |
| I276 | Surface changed-contract proposals before dependent implementation. | suites/workflow/performance/SKILL.md:211-212 | rule |
| I277 | Use `to-spec` when contract recording is in scope. | suites/workflow/performance/SKILL.md:212-213 | routing |
| I278 | For an optional worked example, read FSearch. | suites/workflow/performance/SKILL.md:215 | routing |