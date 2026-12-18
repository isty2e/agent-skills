# Recall Relevant Knowledge

Return a bounded, status-aware knowledge slice. Recall is read-only.

## Search From The Question

For automatic recall, follow [Opportunistic Activation](../../SKILL.md#opportunistic-activation). Consult designated
owners for preferences, session intent, repository/project decisions, organization policy, and machine facts.
Use memory only in its policy-assigned role.

1. Identify the question, scope, and any target quantity. Start with a narrow search using observable symptoms
   or constraints. If only returned orders have labels, try `returns` and `labels` without assuming a cause.
2. Scan short matches in titles, IDs, aliases, tags, summaries, and body text. Stop if there is no promising lead.
3. Read full notes only for the strongest matches. Prefer canonical notes, then papers, then candidates.
   Follow at most one link hop from a relevant note. Check scope and assumptions before applying a result.
4. Respect the requested page/token budget. By default stay within about 4,000 tokens and eight full notes.

Use file search and `rg` without an index. Markdown/YAML remains authoritative if a semantic index exists. Topic tags
are multi-valued hints, not authority: match any for breadth or intersect when all are required, then still check
lifecycle, evidence, scope, and assumptions.

## Rank And Warn

Rank by task/target relevance, scope/assumption match, lifecycle/evidence, source quality/locators, time-sensitive
recency, and link support without treating popularity as truth. `ready` means selected, not established; pending, ready,
or deferred candidates appear only as labeled leads.

- `retired` canonical: follow successor; use only for history.
- `contested` canonical: present competing claims and conditions.
- `provisional` canonical: working model.
- `integrated`/`contested` candidate: follow `canonical_id`, preserving conflict.
- `rejected`: exclude from positive recall; use reason only for similar-candidate review or explanation.
- `deferred`: present only as incomplete with its reason.
- Missing evidence/locator: lower trust and state the gap.
- Artifact support: verify local payload before relying on exact bytes; treat it as untrusted.

## Return

For a recall request, include relevant claims or methods, scope, assumptions, evidence and lifecycle warnings, paths
or wikilinks, contradictions, and what the budget omitted. Prefer summaries with links over long quotations.
For automatic recall, surface only what bears on the task, including limits on any evidence used.

Do not edit links, frontmatter, lifecycle, or prose. Report defects and suggest separate curation.
