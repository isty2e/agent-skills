---
id: candidate-<utc>-<slug>-<random16hex>
title: <Candidate title>
record_type: candidate
knowledge_kind: <mechanism|constraint|method|decision-rule|distinction|synthesis|hypothesis>
status: pending
evidence_state: <unverified|observed|source-backed|corroborated|contested>
canonical_id: null
review_reason: null
tags: []
scope:
  - <where the claim applies>
assumptions:
  - <required assumption>
invalidation_conditions:
  - <condition that would limit, falsify, or supersede the claim>
source_refs:
  - <embedded:evidence-1 | vault:record:<stable-id>#<anchor> | vault:artifact:sha256:<64hex> | stable external locator>
created: <ISO-8601 UTC timestamp>
updated: <ISO-8601 UTC timestamp>
---

# <Candidate title>

## Candidate claim

<One reusable proposition.>

## Actual observation or source claim

<What was directly observed, derived, or stated. Keep this separate from generalization.>

## Mechanism, rationale, or significance

<Explain the mechanism, rationale, or decision significance without broadening the claim merely to
make it look general. Mark unsupported extension explicitly as inference. Use equations or symbolic
notation when they improve precision; define symbols and assumptions and explain the result in
prose.>

## Scope and assumptions

<Explain domain, target quantity, regime, and assumptions.>

## Evidence

### evidence-1

- **Kind:** <observation | derivation | source claim>
- **Direct support:** <What was observed, derived, or stated.>
- **Portable context:** <Material setup, data shape, versions, parameters, and operating conditions.>
- **Result and qualification:** <Result, uncertainty, limitations, and evidence-state qualifier.>
- **Reproduction:** <Portable steps or `not practical`, with the reason.>

<Add stable external or synced-vault locators when available. Do not use local paths, bare filenames,
local ticket or issue names, session IDs, or machine-scoped artifact labels.>

## Invalidation conditions

<What would make the claim fail, narrow its scope, or require revision.>

## Potential reuse

<What might someone observe or ask before knowing this result? Which decision or analysis could it change?>

## Possible semantic owner

<Existing canonical page, or `none found` with search terms used.>

## Related

<Relevant wikilinks to human notes, papers, or canonical pages.>
