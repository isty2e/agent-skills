# Record Model Reference

## Record Types And IDs

Use the resolved template. Keep semantic kind, evidence, review and maturity separate. ID by `record_type`:

- `candidate`: `candidate-<utc>-<slug>-<random16hex>` for one proposed claim and its review state
- `paper`: `paper-<stable-source-identifier>` for one source note (`status: source`). Identify by DOI, arXiv ID, PMID,
  stable citation key, then source-file SHA-256 prefix
- `canonical`: `knowledge-<kind>-<slug>` for one topic's current owner. Synthesis uses `knowledge_kind: synthesis`
- `proposal`: `proposal-<utc>-<slug>-<random16hex>` for preview, delay or risk. `decision`: `create`, `merge`,
  `conflict`, `reject`, `defer` or `retire`. Proposing neither grants authority nor changes candidate status

IDs are unique and immutable, even across renames. Use lowercase kebab-case filenames; for candidates/proposals use the
full ID as stem. Generate independent 16-digit lowercase hex suffixes. `utc`: `YYYYMMDDtHHMMSSffffffz`, e.g.
`20260313t142233123456z`. Legacy unsuffixed IDs remain valid. Frontmatter timestamps: ISO-8601 UTC.

## Managed Frontmatter

Use top-level scalars or flat sequences:

```yaml
scalar_field: value
sequence_field:
  - item
empty_sequence: []
```

Duplicate managed keys, wrong scalar/sequence shape, empty or placeholder items fail validation. You may add rich
YAML, but it cannot satisfy managed fields.

- Candidates/canonical notes: non-empty `scope`, `assumptions`, `invalidation_conditions` and `source_refs` sequences
- Proposals: non-empty `source_refs` sequence
- Papers: scalar `source_ref`. Optional `source_uri`: null or resolvable HTTPS. Optional `source_sha256`: null or
  64 lowercase hex digits; must match any paper artifact reference

## Titles And Topics

New records require a concise, non-empty scalar `title`. Whenever present, it must match the first H1 exactly.
Legacy missing titles warn and display the filename; migration may copy the existing H1 without rewriting claims.
Candidate titles freeze with the claim. Authorized canonical renames preserve ID and useful former names in `aliases`.
Paper titles identify sources; proposal titles conventionally start `Proposal:`.

Candidate, paper and canonical `tags` are optional flat sequences of relevant `topic/<lowercase-kebab-case>` values
(`[]` for none). Search for equivalent topics before adding one. Normalize and deduplicate on write; legacy unnamespaced
or duplicate tags warn. Do not require a registry or directory tree, designate a primary topic or assign meaning to
order. Tags imply no ownership. Keep kind, review state, lifecycle and evidence in typed fields. Reconcile tags at
promotion rather than copying mechanically.

## Knowledge Kinds

Closed `knowledge_kind` set across vaults: `mechanism`, `constraint`, `method`, `decision-rule`, `distinction`,
`synthesis`, `hypothesis`. Theorem, formal proof, experiment and empirical result describe statement or evidence
form, not kind. Classify a theorem by semantic role (constraint, mechanism, distinction or method); empirical
support can apply to any kind. Zero occurrences: distinguish non-observation from impossibility (`distinction`);
use `hypothesis` for an unproved explanation. Direct support is `observed`. Source artifacts retain their own
authority.

## Candidate Status

| Status       | Meaning                     | Next status                                                  |
| ------------ | --------------------------- | ------------------------------------------------------------ |
| `pending`    | Editable, unselected draft  | `ready`, `deferred`, `rejected`                              |
| `ready`      | Selected frozen revision    | `pending`, `integrated`, `contested`, `deferred`, `rejected` |
| `deferred`   | Retained for later review   | `pending`, `ready`                                           |
| `rejected`   | Excluded from integration   | `pending`, `ready`                                           |
| `integrated` | Incorporated into owner     | Terminal                                                     |
| `contested`  | Preserved as owner conflict | Terminal                                                     |

- Capture creates only `pending` with `canonical_id: null` and `review_reason: null`. Refine only the same pending
  claim; preserve `id`, `record_type`, `created` and filename. A material change of proposition or owner, or a split,
  requires a new candidate
- Leaving pending freezes `title`, `knowledge_kind`, `evidence_state`, `scope`, `assumptions`,
  `invalidation_conditions`, `source_refs` and body. To revise ready/deferred/rejected, persist `pending` to withdraw
  selection/disposition before editing. Validate and reselect before integration. Unchanged deferred or rejected
  revisions can return directly to ready
- Selection: human, vault policy or explicit integration request for a named non-applied candidate. Record `ready` for
  that exact revision before curation. Naming a candidate alone never selects it
- Set `updated` on every change. Authorized review may change status, canonical ID, reason, tags and timestamp.
  `review_reason`: one substantive scalar required for defer/reject, optional otherwise. In property editors save
  reason before status. Clear or revise stale reasons on state change
- Only after canonical success set `integrated` or `contested` with the existing owner's ID in `canonical_id`; keep it
  null otherwise. Applied claims are immutable provenance. Reconsider through new evidence and curation

## Evidence State

| State           | Meaning                                                        |
| --------------- | -------------------------------------------------------------- |
| `unverified`    | Requested/inferred without recorded direct check               |
| `observed`      | Direct result with portable material setup and result          |
| `source-backed` | One identifiable external source or complete formal derivation |
| `corroborated`  | Independent sources/derivations/replications agree             |
| `contested`     | Material conflict under compatible scope                       |

Evidence state describes support, not probability, scope, truth, or maturity. Partial derivation/computation is observed;
a complete formal derivation can be source-backed while evolving proof source remains repository-owned, provided the
record preserves statement, assumptions, proof/derivation capsule, and material verification conditions.

## Canonical Lifecycle

| Lifecycle     | Meaning                                                   |
| ------------- | --------------------------------------------------------- |
| `provisional` | Useful owner under active validation/incomplete synthesis |
| `reviewed`    | Scope, sources, and wording explicitly reviewed           |
| `stable`      | Repeatedly useful and undisputed within scope             |
| `contested`   | Preserves unresolved competing claims                     |
| `retired`     | Inactive; names successor or withdrawal reason            |

Lifecycle is curation maturity; age, backlinks, and fluency do not imply stable.

## Conflict

Compare scope, assumptions, definitions, time, and target before conflict. A contested candidate must reference a
canonical note with `lifecycle: contested` or `evidence_state: contested`. Label prose when useful as **Source claim**,
**Interpretation**, **Inference**, or **Open question**.

## Claim Shape

State the claim, scope, assumptions, mechanism or rationale, evidence state, self-contained support, portable
references and invalidation conditions. Missing parts: candidate or provisional only. Candidates and canonical notes
must include an in-scope symptom, constraint or question searchable before the reader knows the answer.

## Source References

Every record needs a self-contained evidence summary. References are replica-resolvable audit and retrieval pointers:

```text
embedded:<anchor>
vault:record:<stable-id>#<anchor>
vault:artifact:sha256:<64hex>#<optional-locator>
paper:doi:10.xxxx/...#<locator>
paper:arxiv:2605.12341#<locator>
paper:pmid:12345678#<locator>
https://<stable-or-versioned-resource>#<locator>
urn:<namespace>:<identifier>
```

- Local observation or derivation: use `embedded:<anchor>` for a capsule with claim, portable setup, versions,
  parameters, conditions, result, qualification, practical reproduction and material omissions or redactions
- Link managed records by stable ID. Keep exact paper locators (page, section, equation, figure or table) and
  immutable URLs when available. Prefer versioned HTTPS and commit-pinned repository lines
- Artifacts preserve immutable bytes; records own meaning and conditions. A hash alone is not a locator.
  The optional `#locator` identifies content within the payload without changing its identity
- Never rely on local paths, bare filenames, ticket/issue names, sessions, machine labels or `user-instruction`
  timestamps. Never store the originating paper path. Legacy local refs may remain as provenance with warnings.
  Replace them with embedded or portable support before carrying evidence into modified canonical notes. Never
  copy transcripts, hidden reasoning, secrets, unnecessary personal data or proprietary content

## Markdown Body

Use standard Markdown/Obsidian notation for quantitative, logical, probabilistic, algorithmic or constraint relations
when it improves precision or falsifiability. Define symbols, domains, indices, units and assumptions nearby; explain
the result and regime in prose. Avoid decorative math. Avoid plugin-local macros unless policy standardizes them.

- Let the reader wrap prose instead of inserting source line breaks at a fixed width. This applies to prose in list
  items too. Preserve intentional line breaks and the structure of paragraphs, lists, quotations, tables, code blocks,
  and display math.
- Use ordinary spacing in prose, as in `for 65 images`, `10 ms`, and `Python 3.12`. Leave code, identifiers, and
  quotations intact.
- Use `$...$` for inline math and put `$$` on separate lines around display math. If generating Markdown through a
  string literal or template, make sure TeX commands such as `\frac` survive escaping.

Read back the saved body to check wrapping, spacing, and math. `validate.py` checks structure, not presentation.
