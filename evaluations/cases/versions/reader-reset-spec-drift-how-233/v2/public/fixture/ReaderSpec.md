# Reader contract (retained document, revision 2024-02)
Reset swaps the input only. It preserves unread bytes, a prior failure, and header acceptance.
After Reset, consume old buffered bytes before touching the replacement input.
This document has no linked change record or evidence that it matches today's implementation.
