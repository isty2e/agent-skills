# Curate Selected Candidates

Integrate selected candidates into canonical knowledge or preserve explicit conflict. For preview or delayed
application, follow [Proposals](#proposals) without changing candidate status.

## Select Authorized Candidates

Follow the [candidate transitions](../reference/record-model.md#candidate-status). Curate only `ready` revisions.
To revise a ready, deferred or rejected claim, persist `pending` with `canonical_id: null` before editing. Validate
and select the new revision again before integration. In property editors, save a substantive defer/reject reason
before status. Update `updated` on every metadata change.

An explicit request to integrate a named non-applied candidate may select it in the same operation: set `ready`, keep
`canonical_id: null`, and update UTC `updated` before curation. Naming without an integration request does not select.
`ready` authorizes ordinary canonical create/merge only, not conflict, retirement, human-note edits, or unrelated
changes.

## Integrate

1. Confirm the exact revision selected for curation.
2. Search canonical IDs, titles, aliases, topics, summaries, body, and backlinks. Resolve owner by meaning, scope,
   assumptions, definitions, and target quantity, not title.
3. Check evidence and portable locators against the [promotion criteria](../reference/admission-policy.md#promotion).
   Verify artifact hashes on every required replica. If support is unsafe or unavailable, state the gap and do not
   promote.
4. Decide:
   - `create`: no owner exists;
   - `merge`: an owner covers a compatible claim;
   - `conflict`: materially competing evidence remains under compatible scope;
   - `reject` or `defer`: no canonical write; set status/reason, keep `canonical_id: null`, update, validate, stop;
   - `retire`: an authorized successor replaces an obsolete owner.
5. Confirm authority for the chosen effect and exclusive modification of that canonical owner.
6. For create, resolve `canonical-entry.md`, or `synthesis.md` for synthesis. Merge retains the owner's record shape.
7. Give a new owner a semantic `title` matching H1. Existing title changes retain ID and useful former names in
   `aliases`.
8. For create/merge, restate enough evidence for the owner to stand alone without the candidate or local source.
   For conflict, preserve each claim and set canonical lifecycle or evidence state to `contested`.
9. Write canonical state first and inspect the diff. Only after success, reconcile relevant candidate, paper and
   canonical topic tags without copying mechanically.
10. Update each applied candidate:

    ```yaml
    status: integrated # or contested
    canonical_id: <canonical ID>
    review_reason: null
    updated: <current UTC timestamp>
    ```

11. Run structural validation.

## Proposals

Use `_durable-knowledge/Proposals/` when the user requests preview/diff, application is delayed, retirement is proposed,
the target is human-owned, or unresolved risk blocks direct application.

1. For merge/conflict/retire, compute target SHA-256; use `null` for create/reject/defer.
2. Resolve `merge-proposal.md`, generate the random-suffix proposal ID, and use it as filename stem.
3. Set a concise `Proposal: <action>` title matching H1.
4. Record proposed body or patch, candidate IDs, source refs, and unknowns.
5. Leave candidate status unchanged during review.
6. Regenerate the proposal whenever the target hash changes. Before delayed merge, conflict or retirement,
   require a matching `base_sha256`.

A proposal describes an action; it does not authorize it.

## Merge Discipline

- Merge only compatible semantic owners; preserve narrower scopes and genuine dissent.
- New evidence does not automatically raise lifecycle or evidence state.
- Keep useful candidate IDs as provenance, but never propagate local paths, filenames, tickets, sessions, or machine
  labels into canonical refs.
- State evidence-driven revisions and rewrite a coherent current model rather than appending fragments.
- Preserve useful equations with definitions, assumptions, and prose interpretation.
- For a human-owned note, link it from an agent-managed owner or propose a named-target edit; never edit it implicitly.
- Retirement needs explicit authority, stable ID and rationale, `lifecycle: retired`, and successor or reason none exists.

## Recovery And Report

Canonical state must precede integration metadata. If metadata fails after canonical success, leave or restore `ready`,
clear/revise stale reason, find the existing owner on retry, and reconcile rather than duplicate. Never auto-resolve
concurrent edits or sync-conflict canonical files.

Report separately: queue-only transition; applied create/merge/conflict; unapplied proposal; candidate left ready after a
failed precondition; and validation or base-hash failure.
