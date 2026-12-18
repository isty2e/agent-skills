# Report format

Modified for security-audit. See [NOTICE](../NOTICE) for licensing and
upstream attribution.

## Generate and inspect

```sh
python3 -B <skill-dir>/scripts/scan-gate.py check <scan-dir>
# After successful preflight and human/agent review of the actual evidence,
# set scan-state.json status to completed.
python3 -B <skill-dir>/scripts/scan-gate.py finalize <scan-dir>
```

`check` validates the five JSON files and their relationships, not the
threat model, report or truth of an attestation. `finalize` repeats those
checks, requires explicit settings, completed status, reviewed source and a
nonblank `threatmodel.md`, then derives `report.md` locally. Only exit 0 on
**finalize** means the current report is ready for inspection. On failure
keep the prior artifacts, report the blocker and correct the source records
rather than editing the output. Never use a previous report as fresh evidence.

The scan directory must be private and quiescent. Use regular files only.
The gate stages writes there and replaces the destination atomically. Repeating
finalization with the same output is safe. A different existing report must
first be archived by its owner. After any input change repeat finalization.

Check the result against the request:

- Scope, snapshot, depth, execution policy, actual checks, full reads,
  exclusions and surface-only coverage remain distinct. A small review can't
  clear the whole repository. No reportable findings is limited to reviewed
  evidence; mention unresolved limitations alongside it.
- Findings are ordered by severity. Keep the status (hypothesis vs validated),
  confidence, conditions, contrary evidence, citations and suggested remediation
  together. Check the exact source and baseline lines yourself. Source snippets
  stay out of the generated report. Redact all notes and the model **before**
  saving: literal rendering is not secret detection.
- Include every unresolved limitation and the evidence that would close it.
  Verify the model's provenance, four sections, assumptions and citations;
  nonblank text alone does not prove an adequate model.
- For a stopped review use the [partial-result rules](status-and-time.md).
  Do not set `completed` just to generate a report.

## Compare reviews

Compare only when requested. Use the reviewed reports and corresponding
receipts, not a rerun. Keep the two snapshot identities, time points and
review policies separate. Check project identity, overlapping scope, depth,
actual coverage, assumptions, evidence and validation conditions. Don't
repoint an old inventory at a new checkout.

Match by affected operation, control, boundary and consequence. An ID or
line is a locator: a move can preserve a finding and the same line can now
describe a different problem. Retain one-to-many splits and ambiguous
matches, naming both source IDs. Report:

- **recurring**: same issue supported on both snapshots;
- **newly observed**: supported only in the newer evidence; not necessarily
  newly introduced;
- **not observed again**: previously reported and comparably rechecked;
- **outside current coverage** or **uncertain**: missing overlap, unresolved
  match, incomplete inputs or changed assumptions.

Never turn absence into `fixed`. Use [fix verification](verify-fix.md) if
requested. Comparison grants no authority to rerun checks, modify either
record, publish or file issues.
