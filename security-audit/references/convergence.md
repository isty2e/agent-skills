# Convergence and exhaustiveness

Modified for security-audit. See [NOTICE](../NOTICE) for licensing and
upstream attribution.

Record one entry per completed pass in `scan-state.json`. Use the actual
`lens`, counts and a concise `note` explaining evidence, decisions and any
change of authority. Rotate lenses, never repeat a lens consecutively.

```json
{"pass":1,"lens":"forward","new_findings":0,"new_rejections":1,
 "new_questions":1,"opened_gaps":["q-001"],"consumed_gaps":["q-001"],
 "note":"The supplied round-trip record answered q-001; rejected import-result."}
```

- `finding_ids` lists the new reportable candidate IDs counted by
  `new_findings`. Retain historical IDs even after re-examination. A repeat
  observation alone is not new.
- `opened_gaps` identifies all `new_questions`, including work resolved in
  the same pass. Omit either ID array only when its count is zero.
- Carry each open item in `gaps` with its evidence, owner pass and closure
  criterion. On closure record its ID in `consumed_gaps` and disposition
  in the note. For a narrower successor open a fresh ID. A closed
  `candidate:<id>` needs the corresponding three receipts, even for rejection.
- `progress` permits new mid-pass gaps. Before closing a pass include them
  in that pass's accounting. Reconcile saved evidence, not just counts;
  a missing question is not proof of closure.
- Set `next_lens` for a planned continuation. See
  [status and time](status-and-time.md) for interruption and limits.

## Standard

Review the requested surfaces, related dependencies and material open
questions. A full pass over the selected work can suffice even if it added
findings. Additional passes need a concrete question. Finish only after at
least one substantive pass, with no pending work, explicit limitations,
[coverage and candidate receipts](receipts.md) and matching findings.
No fixed point or whole-inventory claim. For a diff account for every
changed path, including deletions.

## Exhaustive

Use the same pass accounting, plus the following rules. Each pass consumes
its assigned gaps, checks related paths, records new work and revisits
unresolved file receipts. Unreviewed files and inconclusive decisions remain
open unless their disposition is justified.

## Lenses (rotate, never repeat consecutively)

- `forward`: attacker input → sinks.
- `backward`: sensitive sink → every caller, including siblings.
- `authorization`: each entry × anonymous/caller; compare sibling guards.
- `inverted-assumption`: "suppose control X is broken — what second barrier
  remains, and is it enforced?" Kills single-layer assumptions.
- `data-representation`: aliases, encodings, normalized vs raw forms, copies
  of security state, parser variants, validation-to-use transitions.
- `lifecycle`: retries, cancellation, crash recovery, partial writes,
  restart, migration, concurrent access.

## Exhaustive completion (all must hold)

1. No pass added findings after the last `inverted-assumption` and
   `data-representation` passes: both lenses ran, as separate passes, after the
   last pass with `new_findings > 0`, so every finding faced them.
2. `gaps` is empty: every question closed or recorded in
   `coverage.unresolvable` with the proof that closed it as untestable.
3. Every inventoried file has a final receipt in `coverage.reviewed_files`
   (`reviewed` or `excluded` with a reason). No `deferred` left.
4. Every candidate has its three receipts; a deferred candidate is named by a
   `coverage.unresolvable` record.
5. The final full pass has both `new_findings: 0` and `new_questions: 0`.
   A quiet earlier pass cannot close work discovered by a later pass.

An unavailable surface is never "covered": it is `excluded` with the reason, or
`unresolvable` with the exact missing evidence.

## Limits on convergence claims

- A pass that only re-reads the same files with the same lens does not count.
- "No new findings" with an unresolved gap is not quiescence.
- A rejection reopened by new evidence is a new gap, not a new finding, until
  validated.
- No fixed pass quota. Per-pass caps do not reset a shared allowance or
  override a hard limit. If stopped early mark the review incomplete.
