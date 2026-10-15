# Source adaptation and license

P2: p-limit/index.js at a8a6fbec4e0e866d6d779b10889bb4f5567e70eb.
Upstream: https://github.com/sindresorhus/p-limit
Static source facts: resumeNext reserves a slot before run; run resolves the caller with result,
awaits result in try/catch, then calls next to release and resume waiting work.
These source facts inspired the reservation/adoption distinction; they do not prove our sketch
or a later queue revision. The sketch, goal, adapter and diagnostic design are independently
authored narrow adaptations. No upstream workload or test result is represented as executed.
MIT license and Sindre Sorhus attribution are preserved in source-LICENSE.txt.
Public packet carries the problem, capabilities and requested outputs, never private verdicts.
Private rubric requirements are publicly entailed. No answer text appears in public context.
