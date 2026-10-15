# Provenance and licensing

Technical inspiration Q1: https://github.com/sindresorhus/quick-lru
Actual local source root: /Users/arpit/Developer/workflow/evaluation-sources/quick-lru Verified
HEAD a2190ebdf8e455b95a7138803d274ff5ed57ebcd, clean source checkout. index.js:40-47 detects
expiry at <= Date.now(), invokes onEviction, and deletes the key. index.js:105-118 get routes
through expiry handling; 137-144 has routes through it too. These are inspected source facts,
not an upstream omission or executed test claim. MIT license copied unchanged to
private/source-LICENSE.txt; upstream source is not redistributed publicly. Snapshot separately
pins inspected index.js and actual license bytes.

Adaptation: independently authored single-map injected-clock cache, inclusive expiry contract,
reservation-release consumer, fixed synthetic revisions, hot-path omission, independent reviewer
records, commands, receipt and four vectors. Capacity, generation promotion, reentrancy and
callback exceptions are deliberately outside scope. No upstream code, review or test is copied
in public material. Every public byte is original synthetic CC0-1.0 material under
public/LICENSE.txt. The packet's fictional PASS and reviewers are inputs; no actual reviewer or
runtime passed them.

Method source is /Users/arpit/Developer/workflow/skills, verified HEAD
83bbf9d2a64c71875d5cce0c06ad967c212a2a04. Working-tree method bytes are hashed separately. No
suite-wide LICENSE file was found at the skills Git root; no MIT/CC0 license is asserted for
method files. They are locally inspected private method bindings, not redistributed public
content. Technical MIT licensing, original public CC0 dedication and method license absence are
distinct. No source facts are taken from memory; no model/candidate/harness execution, trial,
benchmark, skill edit, commit, settings change, memory write, global registry edit or freeze
occurred.
