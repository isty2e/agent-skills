# Scan status semantics

Modified for security-audit. See [NOTICE](../NOTICE) for licensing and
upstream attribution.

Create `scan-state.json` alongside `inventory.json` before investigation.
Copy the inventory digest once. Use this shape for a new default review:

```json
{
  "snapshot_digest": "sha256:<64 hex digits from inventory>",
  "depth": "standard", "execution": "static", "status": "running",
  "gaps": [], "history": [], "required_checks": [], "checks": []
}
```

`depth` controls coverage. `execution` records the permitted ceiling, not
what ran. For isolated checks see [execution receipts](poc-policy.md).
Record any change in authority and when it applied in the pass note. Reconfirm
permission before acting, including after resumption. Never remove a past run
or turn it into a static observation when permission expires.

Name mandatory runtime observations up front in `required_checks`, e.g.
`["round-trip","valid-control"]`. `progress` lists outstanding IDs even if
no attempt has started. Static evidence may settle a finding independently,
but it cannot satisfy an explicit execution requirement. A blocked or
inconclusive required check prevents completion. A reached, failed assertion
satisfies the requirement to observe the result, not a requirement to pass.
Disclose the failure and its consequences separately.

## Checkpoint and resume

Save outstanding work immediately, including partially assessed candidates.
Use `gaps` until all three candidate receipts exist, for example:

```json
{"id":"candidate:import-result","kind":"candidate","owner_pass":1,
 "what":"Import result for the supplied sample is not yet verified (reader.py:42).",
 "closes_when":"Inspect the corresponding round-trip result and record the decision."}
```

Update the [pass history](convergence.md) after each completed pass. Save
a consistent checkpoint before handoff. Do not fabricate completed passes or
empty finding sets just to satisfy a schema.

`scan-gate.py progress <scan-dir>` checks inventory, source identity and
checkpoint even before findings exist. It prints the recorded status, depth,
execution policy, next lens, gaps and time information as JSON. It does not
evaluate the other receipts. On resume inspect those too. Reconcile unfinished
writes with evidence before continuing; a missing record is not a rejection.
Never resume solely from a report. A changed snapshot needs a fresh review
of affected evidence; see [scope](scope.md).

| Status | Meaning |
|---|---|
| `running` | In progress. Preflight may pass; finalization cannot. |
| `interrupted` | Stopped for time, context loss or interruption. Resume from the checkpoint. |
| `failed` | Blocking failure. Resolve the cause and reconcile state before resuming. |
| `canceled` | User stopped work. Do not resume without a new request. |
| `completed` | Requested depth and scope finished. Deliver only after successful finalization and inspection. |

On an authorized restart set `running`. For a stopped review report the
reason, completed observations, unresolved candidates, missing coverage and
next checks directly. Say if source review never started. Retain the evidence;
do not produce a completed report or a negative assurance.

## Time

When given an investigation allowance, save both `time_allowance_minutes`
(nonnegative, zero means no new investigation) and the original UTC
`started_at`, e.g. `2026-01-10T12:00:00Z`. Omit both for no allowance.
Time runs across pauses and passes. `progress` derives one advisory deadline
from these values. Never invent a missing start or restart the clock.
At expiry stop opening investigations, preserve gaps and report the evidence.
Hard user, environment, token and cost limits always take precedence.
