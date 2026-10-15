# Provenance and limits

Source: sindresorhus/p-limit, revision `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`. The complete
upstream `index.js` and MIT license are included under `public/source/`; hashes are in
`private/source-pins.json`. Static inspection confirms default queue dropping, optional shared
AbortError rejection, and active reservations lasting until result settlement.

The queue wrapper and legacy/batch callers, repository paths, Plan, and Task records are fictional
downstream adaptations. No downstream code or tests are supplied. No product code was installed,
executed or tested. Artifact CLI observations are actual author-side checks on the private reference
roots; they do not prove candidate activity or product behavior.
