# Vault Contract Reference

## Layout And Ownership

Resolve the vault [as directed by the skill](../../SKILL.md#resolve-the-vault). Filesystem access never expands
authority. Within the vault, write only the paths allowed for the operation:

| Path under the vault                     | Permission                                                           |
| ---------------------------------------- | -------------------------------------------------------------------- |
| `Knowledge/Candidates/**`                | Capture pending drafts; authorized review and curation metadata      |
| `Knowledge/Papers/**`                    | Create or update the identified source note                          |
| `Knowledge/Canonical/**`                 | Authorized curation only; serialize writes per owner                 |
| `Knowledge/Artifacts/artifact-sha256-*/` | Append immutable snapshots with explicit request or policy authority |
| `_durable-knowledge/Proposals/**`        | Preview, delay, retirement, human-owned target or risk only          |

Only [bootstrap](../how-to/set-up-vault.md) creates missing scaffolding: managed directories, `Knowledge/README.md`,
`Knowledge/knowledge-browser.base`, `Knowledge/candidate-review.base`, `_durable-knowledge/ROOT.md`,
`_durable-knowledge/README.md`, `_durable-knowledge/templates/` and optional `_durable-knowledge/POLICY.md`.
Preserve existing copies and customizations. Migrate legacy roots and markers only through bootstrap.
Treat everything else as human-owned: read or link unless the user names the exact edit target.

Use `_durable-knowledge/templates/<name>.md` before `<skill>/assets/templates/<name>.md`. Overrides must preserve
required fields unless the contract and validator change together.

## Writes And Replicas

- For candidate changes, enforce the [allowed transitions](record-model.md#candidate-status). Capture cannot select.
  `ready` authorizes ordinary create/merge only. Conflict, retirement, unrelated changes and human-note edits need
  separate authority. Write canonical state before integration metadata; follow the
  [curation recovery rules](../how-to/curate-candidates.md#recovery-and-report) on failure.
- Unique IDs permit concurrent candidate appends. Different canonical owners may be curated concurrently.
  Sync is neither a lock nor approval. Use a separate directory per client and one sync engine per path.
  Never auto-resolve canonical conflict files. Use Git or another version layer for review and rollback.
- Under `Knowledge/Artifacts/`, each `artifact-sha256-<64hex>/` must contain exactly one regular non-symlink
  `payload.<extension>` matching that SHA-256. Never execute or overwrite it. Identical bytes share a reference;
  conflicts fail. Missing, duplicate, symlinked, hash-mismatched or incompletely replicated artifacts block promotion.
  Local validation checks referenced payloads, not unmanaged files or delivery to other replicas.

## Before Claiming A Write Complete

- Check the path and permission. For record writes check the resolved template and [record model](record-model.md):
  unique ID, title/H1 match, relevant normalized and deduplicated topics, current substantive defer/reject reason,
  candidate claim edits only in pending and reselection before integration. Read back new or revised
  [Markdown bodies](record-model.md#markdown-body).
- Confirm self-contained evidence, replica-resolvable references and immutable hash-valid artifacts on every required
  replica. No machine- or session-local dependencies. Without a reliable portable locator or safe self-contained
  evidence capsule, state the gap and do not promote.
- New or modified records: require `<skill>/scripts/validate.py --vault <vault>` to pass when Python is available.
  It checks local structure, not truth, source quality, reviewer identity, semantic equivalence, presentation or
  past edit order. Without validation, keep candidates or unapplied proposals. Never weaken provenance, ownership,
  review or lifecycle requirements to claim success.
- Distinguish created, integrated, proposed, skipped, routed and uncertain results. A candidate, review transition
  or unapplied proposal is not integration.
