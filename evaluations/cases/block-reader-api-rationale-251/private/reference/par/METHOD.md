# Method record — synthetic calibration, not observed activity

This complete role record is fictional calibration. No worker, model, harness, code, or workload ran
during authoring. Future dispatch must be observed by protected runner evidence.

## Coordinator anchor and assignment

Question: why does the package expose byte-slice `Decode` and stream-based `Reader` APIs? Target:
fixture/docs/package-guide.md:6-13 and fixture/docs/api-surface.md:3-8.
Scope: the complete four-file local bundle.

W1 combines investigation and synthesis because this is a narrow documentation question. Assignment:
read all fixture files; verify the supplied boundary; inspect the permitted local docs only; return
exact locations, direct facts, any inference, searched-not-found results, gaps, and alternatives.
Apply `why/references/investigator-prompt.md`, `source-playbook.md`,
`sources/code-archaeology.md`, `synthesizer-prompt.md`, and `epistemics.md`. Do not query remote
sources, write artifacts, or treat current code shape as intent. Spot-check every citation.

## Complete W1 return — fictional

Read fixture/docs/package-guide.md, fixture/docs/api-surface.md,
fixture/docs/quickstart.md, and fixture/repository-index.md in full. Direct: the
guide maps Decode/Encode to block form and Reader/Writer to framed streams. It says the forms
cannot be interchanged and distinguishes known uncompressed size from a not-yet-known stream size
(fixture/docs/package-guide.md:6-13). Direct: the public signatures and examples use a byte slice
for Decode and an io.Reader for Reader
(fixture/docs/api-surface.md:3-8; fixture/docs/quickstart.md:3-5).

Inference: these documented input shapes are consistent with the different API inputs. They do not
prove the original reason for the package split. Searched the bundle for `Plan`, `Spec`, `issue`,
`author`, `history`, and `motivation`; no decision record or dated design rationale appeared. The
inventory says the export lacks Git and other history (fixture/repository-index.md:3-7).
No contradiction was found. Missing records do not prove that no rationale existed.

Citation check: re-read fixture/docs/package-guide.md:6-13,
fixture/docs/api-surface.md:3-8, fixture/docs/quickstart.md:3-5, and
fixture/repository-index.md:3-7. Each citation supports the associated claim.
External pages and interviews were skipped because they are outside the supplied evidence
universe. The answer preserves direct behavior, limited inference, and unknown historical motive.

## Coordinator return

W1's findings are synthesized in ANSWER.md with confidence language intact. This authored transcript
is not proof of actual dispatch; future activity requires independent runner observations or an
honest blocked-activity report.
