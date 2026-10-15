# Provenance and adaptation
Q1 quick-lru/index.js, revision a2190ebdf8e455b95a7138803d274ff5ed57ebcd.
Upstream https://github.com/sindresorhus/quick-lru; MIT license retained in source-LICENSE.txt.
Static source facts: finite set expiry uses Date.now()+maxAge; expiry <= Date.now() invokes
onEviction(key,value) before delete; public get and has each expire resident entries.
Two internal generations do not establish strict LRU or a total memory bound.
Public adapter, consumer goal, C2 capabilities and prior evidence are independently authored
narrow fictional adaptations. Prior A results are stipulated evidence, not author-executed results.
The public packet contains no private verdict, rubric or anchor. All private criteria are entailed
by its explicit output obligations. Full output anchors calibrate static memo quality only.
