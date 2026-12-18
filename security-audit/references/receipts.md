# Receipts: file and candidate coverage

Modified for security-audit. See [NOTICE](../NOTICE) for licensing and
upstream attribution.

A surface is covered only when a receipt proves it, never because it appeared
in `rg` output or a search hit. `scripts/scan-gate.py check` verifies that
receipts are complete and consistent; it cannot verify that the reading
happened, so a receipt is an attestation — write only what was done.

## Standard surfaces

In `coverage.json` record `snapshot_digest`, `reviewed_files`,
`supporting_files` and `unresolvable` (empty arrays when applicable).
For standard reviews add `surfaces` for focused reads, for example:

```json
{"name":"Import round trip","paths":["reader.py","writer.py"],
 "note":"Checked both ends of the format. Reader accepts the current writer output."}
```

List actual inventoried paths. Explain the operation, supporting evidence,
outcome and relevant limits in `note`. A surface does not certify full reads.
Account for each explicitly requested scope, and for every changed path in
diff modes. Directories can have selected surfaces; identify what you left
out. No surface may claim an excluded file. At least one primary path needs
a surface or full read. Empty scope or exclusions alone are not assurance.
Never silently skip requested work; use gaps or disclose a limitation.

## File receipts

Use `reviewed_files` for full reads, exclusions or pending files. Exhaustive
requires one per inventoried path even if surfaces are also present. Attest
`coverage.snapshot_digest` only after reviewing that source; see
[scope](scope.md).

```json
{"path": "src/server.py", "disposition": "reviewed", "read_full": true,
 "items": ["authz", "path", "render"], "note": "all routes; no SSRF guard at :651"}
```

- `reviewed` requires `read_full: true` and the checklist `items` actually
  applied (ids from `references/checklist.md`). If a full read is required
  but unfinished, use `deferred` with what remains in `note`.
- `excluded` requires a `reason` — `generated`, `vendored`, `binary`,
  `test-only`, `documentation`, or `static-asset` — and a `note` saying how
  that was established. "Screened", "no sink found", or a search miss is not a
  reason: such a file is `reviewed` or still `deferred`. Exclusion never
  implies safety, and the report counts exclusions by reason.
- A deleted file is reviewed from the diff's baseline (`references/diff-mode.md`);
  record what control its removal stopped enforcing.
- A symlink is reviewed as a link (its target string and who resolves it); do
  not follow it out of the target.
- Files read only to explain an in-scope path (diff mode) go in
  `supporting_files[]` with why they were needed, not in `reviewed_files`.

## Candidate receipts

During investigation keep a pending candidate in [gaps](status-and-time.md).
On disposition give it a stable slug and three receipts in `candidates.json`
(`schemas/candidates.schema.json`):

```json
{
  "id": "ssrf-pdf-link-fetch",
  "title": "PDF link fetch reaches internal hosts",
  "locations": {"entrypoint": "server.py:230", "root_control": "server.py:230",
                "sink": "server.py:231", "concrete_implementation": "webpage.py:45"},
  "discovery": {"method": "forward trace", "evidence": "...", "survives": true},
  "validation": {"disposition": "reportable", "method": "static", "confidence": "medium",
                 "confidence_rationale": "...", "evidence": "...",
                 "counterevidence_or_proof_gap": "...", "survives": "yes"},
  "attack_path": {"decision": "reportable", "severity": "medium",
                  "severity_rationale": "...", "change_conditions": "...", "proof_gap": "..."}
}
```

- `validation.disposition`: `reportable`, `suppressed`, `not_applicable`, or
  `deferred`; `method` is a `references/validation-methods.md` id.
  `reportable` needs `survives: yes`; `suppressed` and `not_applicable` need
  `survives: no` and an `attack_path.decision` of `ignore`.
- Runtime methods require `validation.check_ids` pointing to inspected
  `passed` or `failed` [checks](poc-policy.md) on the same snapshot.
  Static takes no check IDs. A blocked or inconclusive attempt stays in
  `checks`, never as proof. If static evidence settles the issue independently,
  record that basis. Otherwise preserve the missing evidence.
- `attack_path.decision`: `reportable` (with `severity`), `ignore`, or
  `deferred`.
- Reportable in both receipts → `findings.json` `findings`; suppressed,
  not applicable, or ignored → `non_findings`. A candidate deferred in either
  receipt stays out of both and must be named by a `coverage.unresolvable`
  record (`candidate` field) carrying the exact missing proof.
- Keep independent instances distinct even when they share a helper.
  A location helps distinguish occurrences; the stable candidate ID is a
  lowercase hyphenated slug, not a line number.
- A re-examination that changes a receipt moves the old receipt into the
  candidate's `history[]` (pass, phase, receipt, reason); never delete it.

## No implicit coverage

- A candidate in a report but not in `candidates.json` is uncovered.
- Unreceipted paths are not reviewed. Missing required coverage prevents
  completion. An empty finding set does not change that.
