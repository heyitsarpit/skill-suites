# Source and adaptation

QuickLRU https://github.com/sindresorhus/quick-lru at
 a2190ebdf8e455b95a7138803d274ff5ed57ebcd informs expiry acceptance only.
Static source facts: index.js:40-46 expires at deadline <= Date.now(); 105-118 get applies expiry;
120-131 set refreshes expiry; 137-146 has applies expiry. test.js:307-339 covers expiry/refresh.
No source tests or implementation executed. Public cache and driver independently authored.
Adaptations: simplified single map, string values, injected owned clock, local CLI driver, explicit
independent expired has instance and invented product revision. No LRU, capacity, callback,
reentrancy, persistence, concurrency or wall-clock guarantees imported. No original code copied.
Full MIT notice retained in source-LICENSE.txt. source-NOTICE.txt records attribution.
Source and method hashes live in external
reviews/preview-cache-runtime-015/versions/v2/snapshot.json.
