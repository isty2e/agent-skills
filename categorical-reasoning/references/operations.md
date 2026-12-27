# Operations on views

## State replacement

Read now, predict `q(next_a(x))` after `a`, or replace state? Reports need no closure. Model a deterministic
system as a coalgebra `δ_X: X → F(X)`. Encode reads and, per input, disabled steps, termination or continuation
with results, errors, effects and any successor. For view `p: X → S` solve for a transition making `p` a
coalgebra morphism:

```text
δ_S ∘ p = F(p) ∘ δ_X      F(p) maps only the successor through p
```

- Equal views must agree on the right. Refine with short separating continuations. Factor updates through
  local inputs where possible; coordinate shared constraints and effects.
- For exact deterministic replacement seek a **bisimulation**. Relate initial states. Reachable related pairs
  must match reads, enabledness, results, errors and effects per input, with matching termination or related
  successors. One reference state may relate to both cold and warm caches. Induction covers finite
  continuations, not progress. Samples can't prove closure.
- Fix promised replay inputs and track consumption. Test both fork orders against independent replays.
  Challenge merges with legal continuations including caller decisions.

Fix input `a`. Let `D` be the states where the step yields a successor on which the exact read `q` is
defined. Include in `p` the inputs the actor can legitimately obtain at the time of use. On `D`, solve
`q ∘ step_a = r_a ∘ p`. If the actor must also reproduce whether the read is defined, equal views must
agree on membership in `D`. Check enabledness, refusals, termination and effects separately.

In the [editor](worked-cases.md#undo-depth-and-saved-text), even without a `canUndo` query, undo must
report refusal for `[A]` and succeed for `[A, A]`. Both leave `A` on screen. A client that only forwards
requests needn't distinguish these histories if the server does.

For [indexed reads](constructions.md#which-combinations-of-reads-can-occur), try expressing each new read
using old reads at shifted indices. A recurrence needs a base case and a domain, not an arbitrary cutoff.

## Families and naturality

Test the square before swapping paths. Narrow output may need full context. Check binding time before
substituting a later lookup. For a family indexed by scope, time or context, name functors `F, G: I → C`.
Check both preserve identities and composition. Solve jointly for `ηᵢ: F(i) → G(i)`: every `u: i → j`
forces `G(u) ∘ ηᵢ = ηⱼ ∘ F(u)`. Claim naturality only where all squares commute, possibly after passing
to a compatible quotient. Otherwise report only established observational agreement.

## Combining summaries

Can a summary `p` of words be a monoid homomorphism? Solve `p(x) ⊗ p(y) = p(x ++ y)` for `⊗` with unit
`p(empty)`. On the image this works iff `ker p` is a congruence. Try separating equal summaries with a prefix
or suffix. Check empty input, cuts and regrouping. For possible reordering or duplication, show invariance
or enforce required order and multiplicity.
