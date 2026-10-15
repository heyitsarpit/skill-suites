# INC-17 synthetic postmortem
01 | 2026-02-11 | Ada | During Harbor replay, listener A unsubscribed itself.
02 | Direct array iteration then skipped B; B did not receive the close notice.
03 | Impact: a local preview stayed open until the next replay. No security impact assessed.
04 | Action: preserve the roster of each delivery phase when subscriptions mutate.
05 | A single roster for the whole emission was rejected: a topic callback may attach a
06 | wildcard observer which must see the current notice. See Task.E17 and R18.
07 | We did not investigate whether callback exceptions should be isolated.
08 | Follow-up 2026-02-13 | Len | Closed after R17/R18 review; no timing benchmark retained.
