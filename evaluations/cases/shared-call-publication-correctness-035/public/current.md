# Current independently authored pseudocode

Registry already owns map<Key, Call>, admission and a uint8 sequence.
Call stores mutable result, a ready flag and a list of receipts.
Current admission checks map length before looking for an existing key and increments the sequence
with wrapping arithmetic. It appends any number of receipts.

Current finish(handle, result):
    if handle.wasLeader:
        ready = true
        release all receipts
        call.result = result
        delete map[handle.key]

Current wait(receipt) reads the mutable call.result after ready becomes true.
Handles contain key and sequence, but finish trusts the prior wasLeader fact.
These are proposed mechanics, not execution evidence. Replace the invalid mechanics in your memo.
