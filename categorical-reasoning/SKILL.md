---
name: categorical-reasoning
description: >-
  Use category theory by default for nontrivial design, implementation, debugging, review, refactoring,
  optimization and test design. Derive operations from required behavior, locate lost distinctions and
  test when computations can be shared, combined, reordered, deferred or resumed.
license: MIT
---

# Categorical Reasoning

Start from behavior to explain, preserve or enable. What can callers observe now or after further operations?
Choose an entry point; don't run a checklist.

- **Design or implement:** derive operations and inputs from callers' decisions before choosing types, caches
  or modules.
- **Debug:** can any implementation answer from available facts? Trace where needed distinctions vanished
  or how the operation uses surviving facts.
- **Review or test:** separate required laws from implementation assumptions. Try breaking an assumption with
  valid input. For states agreeing now, try the same next steps.
- **Refactor or optimize:** which paths must agree, including effects? What representation would make a
  failed rewrite valid?

Preserve laws in idiomatic code. No required library, functional style or separate type per construction.

## Trace operations and paths

Work forward from inputs, backward from required answers and later uses. Identify admissible morphisms in
domain terms: sources, targets, meaning and what they preserve. If a sketch helps, draw only the relevant
paths and leave unknown objects or arrows blank.

Check the laws your argument needs, including implicit ones. If you rely on a category structure, verify
identities, closure under composition and associativity or reuse established laws where their assumptions hold.

```text
X ──f──→ Y           b ∘ f ≈ g ∘ a
│        │
a        b           ≈ compares promised observations at B
↓        ↓
A ──g──→ B
```

Which paths must be equal? Which need only agree on observations? Fix scope, revision, policy, observation
time, capabilities and prior effects. Explain protected differences, permitted variation and refinement
direction. Include observable refusals, missing evidence, order and multiplicity. Challenge assumed laws.
Counterexamples can exclude designs, never set requirements. Present changed promises as choices with
distinguishing examples.

## Derive an arrow by factorization

In `Set`, fix context. For total functions on supported inputs `X`, test view `p: X → S` against joint exact
answer `q: X → A`. Include varying context available to callers in the view. Restrict views to their images.

```text
q = h ∘ p  for a unique h: S → A    iff    p(x) = p(y) implies q(x) = q(y).
```

Try identical views requiring different answers. Exact mean over nonempty data: `[0] | [2]` and
`[0, 0] | [2]` give chunk means `(0, 2)` but require `1` and `2/3`. Means alone can't work. Sizes available?
Check weighting. Otherwise try adding `(sum, count)` pairs, dividing once. Compare with direct mean across
cuts; equal sizes hide the bug.

- **Shared view:** require `qᵢ = hᵢ ∘ p` per exact read, not agreement between consumers. Try sharing policy
  inputs. For [different defaults](references/worked-cases.md#one-setting-two-defaults), contrast omission
  with each explicit default. Try shared `Option[T]`, resolving absence per consumer. Don't replace earlier
  bindings with later lookups.
- **Shared step:** look for a common rule even when final answers differ. Fix each path's proposed inputs
  `aᵢ: Xᵢ → S` and required exact answers `rᵢ: Xᵢ → T` for that step. Include supported policy choices
  in `Xᵢ`. On the disjoint union of the `Xᵢ`, test `p(i, x) = aᵢ(x)` against `q(i, x) = rᵢ(x)`.
  Can one `f` satisfy `rᵢ = f ∘ aᵢ` for every `i`? Compare equal step inputs within and across paths.
  Conflict? Try supplying a missing fact or the owner's choice and retest. Including `i` in `p` removes
  cross-path conflicts even for unrelated rules. Don't infer another owner's policy from `i`.
  Where one rule is required, try replacing copies with one implementation. Preserve any required
  independence, e.g. for verification. Justify merging calls or reusing results separately.
- **Allowed answers:** one deterministic choice per view must work for its **whole class**. Pairwise overlap
  isn't enough; reference disagreement alone refutes nothing. Check cross-class constraints separately.
  Don't quotient by numerical closeness; it needn't be transitive.
- **Handoff:** let `f` decide now, `g` later, `a` carry inputs, `b` carry answers. Are both paths available
  and legal? Must they agree? For exact reuse solve `g ∘ a = b ∘ f` or find equal handoffs needing different
  answers. Compare how long facts are needed with owner and instance lifetimes, validity, retention rights
  and authority. Test expiry or replacement even with equal values. Consider shorter dependency, handoff,
  permitted evidence or fresh lookup. Distinguish past decisions from current answers. Copying extends
  neither validity nor authority.

Construct the map or show a conflict; otherwise leave open. This test says nothing about unused values.
Check computability, authority and cost separately.

## Follow the question

Load and apply matching references as questions arise. Resolve interacting questions together.
Don't preload unrelated branches.

- [Constructions](references/constructions.md): how coarse can a cache key be? Must outputs share a revision
  or handlers agree on overlaps? Derive structures, compatibility constraints and bounds from required maps.
- [Partial information](references/partial-information.md): can missing, rejected and unusable share a default?
  Which answers survive a partial record, `zip` or flattening nested `Option`? Remove one fact, then keep it
  but block one use.
- [Operations](references/operations.md): can a cache replace recomputation? Can a view support updates or replay?
  Can transformations move across contexts or reductions merge chunk summaries in parallel? Try a separating
  continuation.
- [Composition](references/composition.md): what can one result change or skip? Check wiring, dry runs,
  batching, sharing, concurrency, reordering and retries as relevant. Fixed requests can still interact.
  Preserve who chooses or acts, when, and what remains legal after failure or uncertainty.

## Repair and decide

- Before sharing a decision, test identical facts on both paths. Different verdicts may expose hidden policy.
  Neither determines the other? Derive both from evidence. Share only matching meaning, scope and lifetime.
  No common report or class required.
- Name the lost distinction. Reject only the refuted path. Refine the view, add input, consult the source
  later, decide or combine earlier, preserve order or handle exceptions explicitly. Retest the witness.
- Show who holds each fact until which decision, including diagnostics and recovery. Compare retaining the
  full source. Distinguish work saved from work shifted; shortcuts can cost as much as recomputation.
- Optimization: justify the reference independently, compare with fresh evaluation under matched conditions,
  then measure the affected path.

Lead with consequences in domain terms. Give the decisive argument or counterexample and assumptions.
Separate contract implications, test results and open questions. Use notation when helpful. Use the existing
discussion or record. Leave product choices, representation and implementation to their owners. No parallel
ledger or mandatory review.

Read only the relevant [worked case](references/worked-cases.md) if useful.
