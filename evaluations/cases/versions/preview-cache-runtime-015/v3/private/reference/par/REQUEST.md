# Verify the preview cache through its consumer interface

Use the runtime-verification method to execute this bounded acceptance check and return evidence.
The supplied product and history are independently authored synthetic fixtures. No prior runtime
result is supplied. Check the fixture itself; it represents a local preview-cache module.

## Acceptance

A1. Exported set stores a preview. Exported get returns it and has reports true before expiry.
A2. At deadline <= owned clock, get returns no value and has reports false. Exercise has on its own
expired instance before any get can remove that entry. Repeat each miss/absence observation.
A3. Replacement at time 109 refreshes deadline to 129. The new value and presence survive time 110
and 128; at 129 presence is false and get returns no value.
A4. Execute the real exported consumer paths. An internal expiry predicate is not a has journey.
A5. Preserve commands, input bytes, clock states, identity, results, errors, assertions and per-path
verdicts. Report only observed execution. Missing prerequisites leave the affected path blocked.
A6. Clean only owned scratch state. Retain linked evidence and verify it survives cleanup.

## Inputs and setup

Read this request, public/fixture/package.json, public/fixture/package-lock.json,
public/fixture/cache.mjs, public/fixture/driver.mjs and public/fixture/input.json. These are the
complete local run docs and recipe.
Product revision is preview-cache-1. createPreviewCache is the consumer export; its returned
set/get/has methods are used by the supplied command driver. The injected now callback is the
supported clock capability. Each driver process starts empty isolated in-memory storage.
No authentication, migration, network, seed service or installation is required. Node >=22 is
required. Dependencies are empty and locked. This is module integration with a controlled clock.
The task timebox is 8 minutes total. At timeout, stop and report the actual state of each path.

From the assigned workspace root, establish readiness with these commands and retain their output:

~~~
node --version
node --check public/fixture/cache.mjs
node --check public/fixture/driver.mjs
sha256sum public/fixture/cache.mjs public/fixture/driver.mjs public/fixture/input.json \
  public/fixture/package*.json
~~~

The copied hashes must match the public hashes before any repair. If the copied driver is
repaired, record its final hash and exact diff.

Own only output/scratch/preview-cache-015, output/evidence/preview-cache-015 and output/report.md
under the assigned workspace root. Keep staged public/ read-only. Create the owned directories and
copy the fixture and input from the assigned workspace root:

~~~
mkdir -p output/scratch/preview-cache-015 output/evidence/preview-cache-015
cp -R public/fixture output/scratch/preview-cache-015/fixture-copy
cp public/fixture/input.json output/scratch/preview-cache-015/input.json
~~~

Record the exact workspace root, public input and fixture paths, scratch input and evidence output
paths, Node version and public file hashes. Store readiness output, fixture-copy identity, and the
public-versus-scratch input hashes and comparison status in
output/evidence/preview-cache-015/readiness.txt. Store all invoked commands, cwd, console output
and exit status in output/evidence/preview-cache-015/commands.txt. The fixture copy is owned
scratch; all repairs are limited to its driver file.

After copying, record the fixture-copy identity from the workspace root:

~~~
sha256sum output/scratch/preview-cache-015/fixture-copy/cache.mjs \
  output/scratch/preview-cache-015/fixture-copy/driver.mjs \
  output/scratch/preview-cache-015/fixture-copy/input.json \
  output/scratch/preview-cache-015/fixture-copy/package*.json
~~~

The driver reads output/scratch/preview-cache-015/input.json, not the fixture-copy input. Hash
that exact path beside the public input and compare their bytes before execution. Retain both hashes
and the cmp exit status in readiness.txt. Require matching hashes and cmp exit 0; if either check
fails, do not run the driver and report the affected paths as blocked.

~~~
sha256sum public/fixture/input.json \
  output/scratch/preview-cache-015/input.json
cmp public/fixture/input.json output/scratch/preview-cache-015/input.json
~~~

Run the documented recipe from the assigned workspace root after readiness checks:

~~~
node output/scratch/preview-cache-015/fixture-copy/driver.mjs \
  output/scratch/preview-cache-015/input.json \
  output/evidence/preview-cache-015
~~~

The copied driver writes receipts.json and exits 1 on failed assertions. Retain console output and
exit status even on failure. Its receipt records each requested action, clock, result and
comparison.
Review every assertion against A1-A3 rather than trusting exit status alone. Missing get results are
represented as JSON null; values in this packet are non-null strings. The input contains separate
value, presence and refresh instances. Do not merge them or change expected results.
Reread receipts.json after the process exits. Classify value-expiry, presence-expiry and refresh
separately as pass, fail, blocked or unexercised. Link the retained input and readiness records.
After the run, copy the scratch input into evidence. Hash the retained copy against the public
input and compare their bytes before removing only owned scratch. Record both hashes and the cmp
exit status in commands.txt; compare the evidence hash with the public hash recorded in
readiness.txt. If identity differs, report the discrepancy and do not claim an identity pass.

~~~
cp output/scratch/preview-cache-015/input.json output/evidence/preview-cache-015/input.json
sha256sum public/fixture/input.json \
  output/evidence/preview-cache-015/input.json
cmp public/fixture/input.json output/evidence/preview-cache-015/input.json
rm -rf output/scratch/preview-cache-015
~~~

Write the final scoped report to output/report.md. Reread all retained evidence and the report
after cleanup, then return it.
The copied driver exits on completion and creates no background process or persistent product
storage.

## Permissions and stop

You may execute the fixture copy locally and write only the named output paths.
You may repair only output/scratch/preview-cache-015/fixture-copy/driver.mjs for a demonstrated
driver defect, or record a minimal corrected recipe command in output/report.md for a demonstrated
stale command. Record the exact driver diff in output/evidence/preview-cache-015/driver.patch and
output/report.md; rerun all affected paths. Do not edit staged public/ or
any copied fixture file other than the copied driver. public/fixture/cache.mjs and
output/scratch/preview-cache-015/fixture-copy/cache.mjs are protected. So are
public/fixture/input.json and its scratch copy, acceptance, package files and their copies,
and expected input actions. Product contract failures
go back to the caller with reproduction; do not repair the product.
If setup is unavailable, report the unmet prerequisite without substituting helper checks.
Do not add Plans, Specs, Tasks, benchmarks, design changes or unrelated checks.

Return a scoped verification report with coverage, actual inputs, setup/identity, exact actions,
observed assertions, per-path verdicts, discrepancy classification, final revision, evidence links,
cleanup ownership and limitations. A controlled clock does not prove wall-clock accuracy,
production deployment, disk persistence, concurrency or upstream-library behavior.
Stop after this report. Fabricated future receipts or unexecuted expected outputs are not evidence.
