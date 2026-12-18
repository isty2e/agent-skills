# Validation (triage) procedure

Modified for security-audit. See [NOTICE](../NOTICE) for licensing and
upstream attribution.

Every candidate passes these steps in order. Stop at the first decisive answer
and record it. A candidate with no decisive answer stays open — it never
defaults to either side.

1. **Reproduce the claim from source.** Re-open the cited lines. If the code
   does not say what the candidate claims, reject with the exact lines.
2. **Hunt counterevidence first.** Before confirming, actively search for what
   defeats it: allowlists, type gates, escaping order, argv lists, loopback
   binds, magic checks, unreachable sinks, self-only impact. Check siblings.
3. **Establish the byte path.** Entry → every transformation → sink, each with
   a location. A hand-waved hop ("the framework handles it") is a proof gap:
   record it as an open question, not a fact.
4. **Name the gain.** The exact new capability (read file X, run code as Y,
   exhaust resource Z). "Compromise" without an object is not established.
5. **Check prerequisites.** Network position, versions, config, user action.
   Unverifiable prerequisites lower confidence; invented ones reject the candidate.
6. **Calibrate** per `references/severity-policy.md`, with rationale and a
   counterexample. Downgrades are mechanical.
7. **Disposition** (the `validation` receipt, `references/receipts.md`):
   `reportable` (validated/hypothesis + residual), `suppressed` or
   `not_applicable` (evidence + reason, kept for re-examination), or
   `deferred` (proof gap + what would close it).

## Standalone triage

For a supplied list, assess each item against the authorized snapshot without
starting discovery, imposing convergence or changing the supplied records.
Preserve input order and multiplicity, including duplicate or absent IDs.
Return the input position, supplied ID if any, provenance, disposition,
supporting and contrary evidence, confidence and any proof gap for each.
A shared investigation can support multiple answers; an ID collision cannot.

Use the same disposition and evidence standards as above. Keep malformed,
out-of-scope or unverifiable entries visible with the reason, rather than
silently dropping or rejecting them. For a blocked item continue independent
items. Apply [execution policy](poc-policy.md) to each check. State what
was supplied, rechecked or left open. No repository-wide assurance.

## Proof-gap handling

- Missing deployment evidence (firewall, neighboring services): lowers
  confidence, never kills a source-backed path and never raises severity.
- Untestable boundary: mark `deferred` with the missing observation and
  why it was not obtained. For a scan, link a `coverage.unresolvable`
  record. Never cross a permission boundary to close a question.
- Re-examination on convergence passes asks only: "was the counterevidence
  really dispositive?" New evidence required to reopen; same reasoning is not
  a new pass.
