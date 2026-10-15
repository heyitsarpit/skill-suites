spec TrieRouterMethodPruning
status    proposed
basis     Supplied request and pinned Hono TrieRouter source.
location  src/router/trie-router
provides  TrieRouter.add, TrieRouter.match

requirements
    R1  Preserve TrieRouter matching results.
        source  public/request.md; supplied node.ts and trie-router.ts.
        must    Return every matching registration in registration order, with current captures,
                wildcard, custom-pattern, optional-parameter, path, duplicate, ALL, and later-add
                behavior unchanged.

    R2  Reduce recurring work for the stated first-seen path workload.
        source  public/request.md.
        must    Explain work avoided on first-seen paths, work retained, registration and memory
                costs, and cases where savings are small. Do not claim an unmeasured gain.

open
    Q1  Implement and verify the proposed change; no product evidence has run.

model
    TrieNode = existing Hono node state plus methodsBelow: Set<string>

    MethodName = string

owner TrieRouter
    lifetime  The router remains mutable through add calls; each later match sees all additions.
    state     The existing Node tree owns method summaries for its reachable registrations.

    invariants
        I1  Every node summary includes every method registered at that node or below, including 
            ALL.
        I2  Each optional expansion updates its traversed nodes before add returns. [@R1]
        I3  Candidate capture construction, scores, and final ordering remain source-controlled. 
            [@R1]

operations
    add(method, path, handler)
        ensures  Existing optional expansion and handler insertion remain; each inserted path adds
                 method to the summary of the root and every node on that path.

    match(method, path)
        ensures  Search skips only subtrees with neither the requested method nor ALL; all surviving
                 branches use the existing predicates and result assembly.

algorithm
    add
        1. For each path emitted by checkOptionalParameter, update the method summary along the
            insertion path, including its root and terminal node, then insert the handler as today.

    match
        1. Before testing or descending into a literal or pattern child, check its summary. Skip it
            only when it cannot contain the requested method or ALL.
        2. Keep current pattern tests and capture propagation, but emit exact-method candidates
            before ALL candidates and return discovery order without the score sort.

    argument
        The summary prunes method-ineligible branches before literal descent or pattern execution,
        including on first-seen paths. It does not avoid path splitting, work for eligible branches,
        or output construction. Each insertion adds membership along its path. Retained memberships
        can approach the sum of distinct descendant methods over all nodes; broad ALL routes make
        many branches eligible.
        Small tries, method-homogeneous subtrees, or ALL-heavy traffic may not repay update and set
        lookup costs. No measured benefit is claimed.

coverage
    @R1
        enforced_by  [@I1, @I2, @I3], existing route predicates and score sort
        open_by      [@Q1]

    @R2
        enforced_by  method summaries and subtree pruning
        open_by      [@Q1]

tests
    T1  Planned compare complete ordered handler and parameter outputs with the pinned behavior over
            literal, parameter, wildcard, custom-pattern, optional, duplicate, ALL, and overlapping
            registrations; include matches after a later add and interleaved ALL results.
    T2  Planned use first-seen paths and varied methods across selective and ALL-heavy tables. 
        Count pattern tests and visited branches with elapsed match work; measure add cost and 
        retained summary memory separately. Predicate reduction with higher total cost is not a 
        demonstrated win.
    T3  Run workflow index, workflow check, and workflow format --check in the output root; inspect
            that spec.index resolves this proposed Spec. These checks establish artifact structure 
                only.
