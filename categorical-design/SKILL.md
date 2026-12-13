---
name: categorical-design
description: >-
  Use only when the user explicitly requests this skill. Derive interfaces from what a system must preserve.
  Test which facts can be shared or discarded and which operations can be combined, reordered, deferred, or resumed.
license: MIT
---

# Categorical Design

Start with a caller’s decision and the product contract. Derive interfaces and operations before types, caches
or modules. Seek missing capabilities, cheaper paths or false unifications. Use only relevant questions.

## Draw the obligations

Work forward from inputs and backward from required answers and later uses. Draw the smallest diagram in
domain terms. Give arrows endpoints and meaning; leave missing maps or objects blank.

```text
X ──f──→ Y           b ∘ f ≈ g ∘ a
│        │
a        b           ≈ compares the promised observations at B
↓        ↓
A ──g──→ B
```

Specify allowed maps, their domains and what they preserve. Fix relevant scope, revision, policy, observation
time, capabilities and prior effects. Explain required equality, protected differences, permitted variation and
refinement direction. Include observable refusals, missing evidence, order and multiplicity. Challenge assumed
laws. Counterexamples can exclude designs, never set requirements. Present changed promises as choices with
distinguishing examples.

### Compare lifetimes

Compare the period of need with owner and instance lifetimes, fact validity, retention rights and authority
to act. Read the square across phases: compute then carry the answer, or carry inputs then compute.
Are both paths available and legal? Must they agree?

If a use outlives its source, consider a shorter dependency, a handoff, permitted evidence of a past decision
or a fresh lookup at use. Separate historical and current answers. Copying extends neither validity nor authority.
Test across expiry or replacement even when values stay equal.

## Construct from the required maps

What maps must **any** solution supply? For diagrams of sets:

- **Supply results:** collect tuples satisfying all compatibility equations (limit). Each valid producer maps
  uniquely into them by its outputs. Pair results (product); for a shared revision keep only agreeing pairs
  (pullback).
- **Accept alternatives:** tag inputs by source. Identify exactly what the diagram forces, closing under
  equivalence (colimit). Compatible handlers induce a unique map out by branching on tags. Mere correspondence
  need not imply identity; keep links when observable.

For other structures, recheck allowed maps. To claim universality, construct the map in the chosen direction
for an arbitrary solution and show the diagram determines it uniquely. This fixes structure up to isomorphism,
not cost or representation. Otherwise compare viable alternatives directly.

### Bound information loss

For total functions on supported inputs `X`, fix context. Test view `p: X → S` against joint exact answer
`q: X → A`. If the caller also sees varying context `c(x)`, test `(p(x), c(x))` as the view.

```text
q = h ∘ p  for some h on the image of p    iff    p(x) = p(y) implies q(x) = q(y).
```

Let `E` be the equivalence closure of required identities at this boundary. `ker p` pairs inputs with equal
views. Every valid view induces unique maps on realized values:

```text
E ⊆ ker p ⊆ ker q           X/E  →  image(p)  →  X/ker q
                           [x]  ↦    p(x)    ↦    [x]
```

The right quotient is coarsest for these reads, not necessarily cheapest. Deterministic operations on views
alone must give equal projected results on equal views. Propagate all forced equalities together. Report any
collapse of protected distinctions.

If any answer in `Q(x)` is allowed, one deterministic choice per view must work for its **whole class**.
Pairwise overlap is insufficient; reference disagreement alone refutes nothing. Check cross-class constraints
separately. Do not quotient by numerical closeness; it is generally nontransitive.

Build the map or show a conflict; otherwise leave open. Check computability, authority and cost separately.

## Test only applicable operations

### State

- Read now, predict `q(next_a(x))` after `a`, or replace state? Refine using short separating continuations.
  Factor updates through local inputs where possible; coordinate shared constraints and effects.
- Exact deterministic replacement: relate initial states. Reachable related pairs must match required reads,
  enabledness, results, errors and effects. Each enabled input must yield matching terminal outcomes or
  related successors. Induction covers finite continuations, not progress. Samples cannot prove closure.
  Reports need no closure.
- Equal views require equal successor views for quotient updates. A more general relation can match one
  reference state to both a cold and a warm cache.
- Fix promised replay inputs and track consumption. Test both fork orders against independent replays. Challenge
  merges with legal continuations including caller decisions.

### Composition

- Test the square before swapping paths. Narrow output may need full context. Check binding time before
  substituting a later lookup.
- Naturality: name two functors with common source and target. Verify both preserve identities and composition
  and every transformation square commutes. State mere observational agreement as such unless maps descend to
  a compatible quotient.
- Combine before vs after projection: check empty input, cuts and regrouping. For possible reordering or
  duplication, show invariance or enforce required order and multiplicity.

### Effects and choice

- Hidden work: keep possible **(event trace, successor)** pairs. Continue per successor and concatenate traces.
  Compare promised outcomes. At each observable choice, match who can choose what and compare successor states
  under the required relation. Compare required distributions, not just possibilities. Preserve required progress
  under refinement.
- Tag outcomes that permit different next steps, such as refusal, uncertain effect or confirmed completion.
  An idempotent state update need not be safe to retry.
- Approval across steps: derive remaining permission from original consent and confirmed outcomes. Assess
  feasibility independently. State when to continue and what to do otherwise.

## Repair and decide

- Before sharing a decision, test both paths on identical facts. Different verdicts may expose hidden policy.
  If neither answer determines the other, project both from evidence. Share only matching meaning, scope
  and lifetime. A shared report or class is optional.
- Name the lost distinction. Reject only the refuted path. Refine the view, add input, consult the source
  later, decide or combine earlier, preserve order or handle exceptions explicitly. Retest the witness.
- Show who holds each fact until which decision, including diagnostics and recovery. Compare retaining the
  full source. Distinguish work saved from work shifted; a shortcut can cost as much as recomputation.
- Optimization: justify the reference independently, compare with fresh evaluation under matched conditions,
  then measure the affected path.

Return the design consequence, law or counterexample, distinguishing example, status (derived, tested or open)
and pivotal assumptions. Use the existing discussion or record. Leave product choices, representation and
implementation to their owners. No category library, parallel ledger or mandatory review.

Read only the relevant [worked case](references/worked-cases.md) if useful.
