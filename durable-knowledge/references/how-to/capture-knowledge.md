# Capture A Durable Knowledge Candidate

Preserve one reusable claim without changing canonical knowledge.

## Select The Claim

Start an unreviewed research corpus with [research extraction](capture-research-knowledge.md). For claims selected
there, reuse the inventory and applicable admission decisions rather than reviewing the corpus per claim.

State one proposition and identify its semantic owner. Keep essential program, study, system, dataset or protocol
scope; strip incidental details. Split when scope, evidence, owner or invalidation differs. Apply every
[admission condition](../reference/admission-policy.md#admission-test) independently to each proposition.

An explicit preservation request does not require central capture. Keep preferences with the designated owner (use
memory only as its policy allows); implementation, proof/run status, and project administration with the project;
admitted self-contained science in candidates; and unsupported science as scoped unverified hypotheses. Never use a
candidate when the correct contextual owner exists.

Search titles, tags and claim keywords in `Knowledge/Canonical/`, `Knowledge/Papers/` and `Knowledge/Candidates/`.
Bound the search. Inspect related deferred or rejected candidates and their `review_reason`. Recreate a claim only
when new scope, evidence, mechanism or reuse value addresses the reason.

- `SKIP` if nothing qualifies; `ROUTE` contextual facts to their owner.
- `DEFER` if evidence, scope or rationale is insufficient.
- `CAPTURE` a new proposition, a material change of proposition or owner, or a split.
- `REFINE` only the same proposition in an existing `pending` candidate.

## Write A Pending Candidate

Use the [record model](../reference/record-model.md). For `CAPTURE`, resolve `candidate.md` and use the full
random-suffixed ID as filename stem. Start with `status: pending`, `canonical_id: null` and `review_reason: null`.
For `REFINE`, preserve identity, type, creation time and filename. Update `updated` and remain pending.

Use a semantic title such as “Flexible post-hoc calibration is variance-limited in small residual samples,” not
“experiment notes from Tuesday.” Exclude timestamps, random suffixes, tickets and activity wording. Reuse equivalent
topics. Separate the observation or source claim from generalization and give the likely owner or owner-search terms.

For local observations or derivations, anchor the capsule under `## Evidence` and use `embedded:<anchor>`.
Add [portable locators](../reference/record-model.md#source-references) where applicable. For authorized exact bytes,
apply the [artifact guide](attach-evidence-artifact.md). If support cannot be made portable safely, keep the claim
unverified or defer and route it.

Validate the record. Never set `ready` or curate during capture. Before revising a ready, deferred or rejected
claim, persist `pending` under review authority. A revised claim needs fresh selection before integration.

## Report

Report candidate path and ID, one-sentence claim, `pending` status and current `review_reason`, evidence state,
prospective canonical owner, promotion blockers, and material routed or skipped. For refinement, state how any prior
disposition was addressed.
