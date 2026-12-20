# Attach An Immutable Evidence Artifact

Use when exact small evidence bytes materially improve auditability and an embedded capsule is insufficient. Attachment
requires an explicit request or vault-policy authority; opportunistic capture must not copy available files by default.

## Choose And Check

Prefer, in order:

1. embedded capsules for short derivations, tables, protocols, and text results;
2. content-addressed snapshots for small immutable reports, JSON/CSV, figures, PDFs, or protocols whose bytes matter;
3. version-pinned URLs, DOI/arXiv/URN/SWH IDs, or commits for large, evolving, executable, or external material.

Do not attach datasets, checkpoints, log trees, builds, or frequently regenerated intermediates merely for
self-containment. Require a regular non-symlink file with an extension, no secrets/unnecessary personal or unauthorized
proprietary data, immutable snapshot semantics, acceptable sync size, and untrusted-data handling without execution.
The source system remains authority for evolving content; the vault owns only hash-identified bytes.

## Attach

```bash
python <skill>/scripts/attach_artifact.py \
  --vault <vault> \
  --file <evidence-file>
```

The command copies and hashes the payload in a temporary directory, then publishes it by atomic rename.
It prints the path and reference:

```text
Knowledge/Artifacts/artifact-sha256-<64hex>/payload.<ext>
vault:artifact:sha256:<64hex>
```

The operation is content-addressed, append-only, idempotent, and never overwrites. A conflicting payload at the expected
hash path fails.

## Explain And Verify

For attachment alone, return the reference. For an authorized record write, apply the
[record model](../reference/record-model.md#source-references). Add the reference with optional `#locator` to
`source_refs` (papers: `source_ref` and matching `source_sha256`). Keep the claim, definitions, protocol, parameters,
data/sample regime, toolchain, result, uncertainty, limitations, reproduction and source ownership in the capsule.
The payload never replaces that summary.

Run vault validation. It checks referenced payloads only. For a standalone attachment, verify directly that exactly
one regular non-symlink payload matches the SHA-256. Confirm every required replica receives the extension and bytes.
If replication is uncertain, keep the capsule sufficient and use an external locator.

## Updates And Failures

- Same bytes reuse the reference regardless of source name or extension; changed bytes create a new hash. Never edit a
  payload in place.
- If record update fails after attachment, retry it or remove the unreferenced artifact only after proving no record
  references it.
- Remove interrupted `.artifact-*` directories only after confirming no attachment process owns them.
- The command streams with bounded memory but sets no universal size limit; policy/operator keeps large material
  external.
- Missing, duplicate, symlinked, or hash-mismatched payloads block curation until repaired.
