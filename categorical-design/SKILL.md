---
name: categorical-design
description: >-
  Use only when the user explicitly requests this skill. Apply category theory to derive interfaces from required
  observations and operations. Test which facts can be shared or discarded and which operations can be combined,
  reordered, deferred, or resumed.
license: MIT
---

# Categorical Design

Start with a caller’s decision and the product contract. Derive interfaces and operations before types, caches
or modules. Seek missing capabilities, cheaper paths or false unifications. Use only relevant questions.

Preserve the laws in idiomatic code. The notation doesn’t require functional programming, a library or a
separate type for each construction.

## Choose the category and draw the incomplete diagram

Work forward from inputs and backward from required answers and later uses. Draw the smallest diagram in
domain terms. Leave unknown objects or arrows blank. Which maps are admissible morphisms? Name their sources,
targets, meaning and what they preserve. Check identities, closure under composition and associativity.

```text
X ──f──→ Y           b ∘ f ≈ g ∘ a
│        │
a        b           ≈ compares the promised observations at B
↓        ↓
A ──g──→ B
```

Which paths must be equal? Which need only agree on observations? Fix relevant scope, revision, policy,
observation time, capabilities and prior effects. Explain protected differences, permitted variation and
refinement direction. Include observable refusals, missing evidence, order and multiplicity. Challenge assumed
laws. Counterexamples can exclude designs, never set requirements. Present changed promises as choices with
distinguishing examples.

### Nullability: which observations rule out `Option[T]`?

Work backward from each required answer `Y`. Fix the other inputs. In `Set`, a total consumer of
`Option[T] = 1 + T` must supply two branches:

```text
Hom(1 + T, Y) ≅ Hom(1, Y) × Hom(T, Y)
                 on None     on Some
```

Given the `Some` branch, what **one** answer works for every reachable case mapped to `None`?
“Is the command known?” can return `false`. Exact replay cannot invent a command. A default, refusal
or skipped action counts only if the contract allows it. If no answer works, seek more evidence, keep
distinct cases or check whether the operation is defined only on `Some`.

Now work forward. Can a valid `x ∈ X` lack a `T`? If every `x` must determine one, keep `t: X → T` total.
A [record](references/worked-cases.md#what-survives-a-recording) `s ∈ S` of `x` may support only a partial
read `S ⇀ T`. Specify **where** it is defined (`i: D ↪ S`) and **what** it returns (`d: D → T`). In `Set`,
the unique `p` making this square a [pullback](#maps-in-ask-for-a-limit) encodes both:

```text
D ──d──→ T
│        │
i        Some
↓        ↓
S ──p──→ Option[T]
```

`p` returns `None` exactly outside `D`. If a caller `u: U → S` needs the value from this read on every call,
solve `u = i ∘ v`. Supply `d ∘ v: U → T` without a fallback, or find a call outside `D`.
For exact agreement compare domains too: checking values only where both paths succeed would accept a
path that always returns `None`.

For a record `r: X → S`, find the largest domain of exact recovery **per observation**. In `Set`, for
any total `f: T → Y`, wherever `t` is recoverable, so is `f ∘ t`. The converse can fail. Try deriving
the answer directly from the record before requiring the full value.

- **Ingress.** Is the field declared? Supplied? Does it establish a value for this subject? Test valid `0`,
  `false` and empty values. Derive the sum of distinct alternatives first. Within each, normalize facts
  that can be missing independently into separate options. If only a compatible pair constitutes a fact,
  try `Option[A ×_V B]` for a pair sharing revision `V`. Remove all optional details: which distinctions
  between alternatives must survive?
- **Egress.** Can this caller use or display the value? Derive each answer from just the facts it needs.
  Pairing only present values with `zip: Option[A] × Option[B] → Option[A × B]` intersects their domains.
  Even if `A` is required, packing `A × Option[B]` into an optional pair this way sends every `(a, None)`
  to `None`. Vary `a`: must any answer change?
- **Composition.** Mapping a partial use over a partial read gives `Option[Option[U]]`. Flattening with
  `join` identifies `None` (no value) with `Some(None)` (value present but unusable here). Which answers
  [factor through](#derive-an-arrow-by-factorization) `join`? More generally, an exact read of `E + U`
  factors through the collapse `E + U → 1 + U` iff it agrees on all reachable reasons in `E`, such as
  omission, explicit `null` or rejection.

Remove one fact, then separately keep it but block one use. Which answers must survive each change?

### Lifetimes: can a decision survive a handoff?

Compare the period of need with owner and instance lifetimes, fact validity, retention rights and authority
to act. Let `f` decide now, `g` later, `a` carry inputs and `b` carry answers. Are both paths available and
legal? Must they agree? For exact reuse, can `b ∘ f` **factor through** `a`? Solve for `g` or try to find
two histories with the same handoff but different required answers.

If a use outlives its source, consider a shorter dependency, a handoff, permitted evidence of a past decision
or a fresh lookup at use. Separate historical and current answers. Copying extends neither validity nor authority.
Test across expiry or replacement even when values stay equal.

## Derive an object from its universal property

Which arrows must **any** solution supply? Take the Yoneda perspective. Specify what a map into or out of
the interface must encode for each test object `T`. How do these data vary with `T`? What represents that
functor, if anything?

### Maps in: ask for a limit

Suppose outputs `A` and `B` must share a revision, given `r: A → V` and `s: B → V`. Solve for `P`:

```text
Hom(T, P) ≅ { (u: T → A, v: T → B) | r ∘ u = s ∘ v }
```

Try `T = P`: the identity must yield the two projections. Each compatible pair must arise from a unique
`T → P` followed by these projections. Check naturality by precomposing with any `T′ → T`. This specifies
the **pullback** `A ×_V B`. Drop the revision equation and the same question gives a product.

In `Set`, try a singleton `T`. If two values of `P` have identical projections but different cache hints,
uniqueness fails. Keep the hint internal or, if callers need it, add that observation to the diagram.

In general, a limit is a **terminal cone**: every compatible producer maps uniquely into it, preserving
its outputs. In `Set` take tuples satisfying all compatibility equations.

### Maps out: ask for a colimit

Reverse the arrows. A colimit is an **initial cocone**: compatible handlers induce a unique map out.
For `A ← K → B`, must handlers agree on `K`? If so, seek the **pushout**. In `Set` start with tagged inputs
(coproduct) and quotient by the equivalence generated by the diagram. Dispatch by tag descends exactly when
handlers agree on identified inputs. Mere correspondence need not imply identity; keep links when observable.

### Domains and bounds

- Where do parallel arrows agree? Seek their **equalizer**. Every input map making them equal factors uniquely
  through it. For a permitted relation, pull it back along the pair instead.
- For monotone `L` between posets, seek a **right adjoint** `R`: `L(x) ≤ y` iff `x ≤ R(y)`. Derive `R(y)`
  as the greatest `x` with `L(x) ≤ y`. Dually `L(x)` is the least `y` with `x ≤ R(y)`. Check existence.

For other structures, recheck allowed maps. To claim universality, construct the map in the chosen direction
for an arbitrary solution and show the diagram determines it uniquely. This fixes structure up to isomorphism,
not cost or representation. Otherwise compare viable alternatives directly.

## Derive an arrow by factorization

For total functions on supported inputs `X`, fix context. Test view `p: X → S` against joint exact answer
`q: X → A`. If the caller also sees varying context `c(x)`, test `(p(x), c(x))` as the view.
Restrict each view’s codomain to its image. In `Set`, ask whether `q` equalizes the projections of the
kernel pair `X ×_S X ⇉ X`. Since `p` is their coequalizer:

```text
q = h ∘ p  for a unique h: S → A    iff    p(x) = p(y) implies q(x) = q(y).
```

This determines nothing on unused values. Let `E` be the equivalence closure of required identities and
`ker p` the pairs with equal views. Take sufficient views respecting `E` as objects, with arrows `p → p′`
given by maps `m` satisfying `m ∘ p = p′`. Seek both universal bounds:

```text
E ⊆ ker p ⊆ ker q           X/E  →  image(p)  →  X/ker q
                           [x]  ↦    p(x)    ↦    [x]
```

If `E ⊈ ker q`, no such view exists. Otherwise `X/E` merges only forced pairs (initial) and `X/ker q` is
coarsest for these reads (terminal), not necessarily cheapest. Propagate all forced equalities together.
Deterministic operations on views alone must give equal projected results on equal views. Report any
collapse of protected distinctions.

If any answer in `Q(x)` is allowed, one deterministic choice per view must work for its **whole class**.
Pairwise overlap is insufficient; reference disagreement alone refutes nothing. Check cross-class constraints
separately. Do not quotient by numerical closeness; it is generally nontransitive.

Build the map or show a conflict; otherwise leave open. Check computability, authority and cost separately.

### Can consumers with different policies share a view?

For exact reads, make each consumer's path commute with its own specification: `qᵢ = hᵢ ∘ p`. Sharing
`p` does not require the consumers to agree. If a path fails, try sharing the input to the policy decision.

For [different defaults](references/worked-cases.md#one-setting-two-defaults), compare omission with
explicitly supplying each default. Try sharing `Option[T]` and letting each consumer resolve
absence. Respect the binding time: a later lookup must not replace a decision fixed earlier.

## Which operations must descend or commute?

### State: can the view step on its own?

Read now, predict `q(next_a(x))` after `a`, or replace state? Reports need no closure. Model a deterministic
system as a coalgebra `δ_X: X → F(X)`. Let `F(X)` encode reads and, per input, whether the step is disabled,
terminates or continues, with results, errors, effects and any successor. For a view `p: X → S`, solve for the
missing transition `δ_S` that makes `p` a coalgebra morphism:

```text
δ_S ∘ p = F(p) ∘ δ_X      F(p) maps only the successor through p
```

- Equal views must agree on the right. Refine with short separating continuations.
  Factor updates through local inputs where possible; coordinate shared constraints and effects.
- For general exact deterministic replacement, seek a **bisimulation**. Relate initial states. Reachable related
  pairs must match reads, enabledness, results, errors and effects per input, with matching termination or
  related successors. One reference state can relate to both cold and warm caches. Induction covers finite
  continuations, not progress. Samples cannot prove closure.
- Fix promised replay inputs and track consumption. Test both fork orders against independent replays. Challenge
  merges with legal continuations including caller decisions.

### Families: derive a natural transformation

Test the square before swapping paths. Narrow output may need full context. Check binding time before
substituting a later lookup. For a family indexed by scope, time or context, name functors `F, G: I → C`.
Check both preserve identities and composition. Solve jointly for components `ηᵢ: F(i) → G(i)`: every
`u: i → j` forces `G(u) ∘ ηᵢ = ηⱼ ∘ F(u)`. Claim naturality only where all squares commute, possibly after
passing to a compatible quotient. Otherwise report only the observational agreement established.

### Chunks: derive the operation on summaries

Can a summary `p` of words be a monoid homomorphism? Solve `p(x) ⊗ p(y) = p(x ++ y)` for `⊗`, with unit
`p(empty)`. On the image this works iff `ker p` is a congruence. Try separating equal summaries with a prefix
or suffix. Check empty input, cuts and regrouping. For possible reordering or duplication, show invariance
or enforce required order and multiplicity.

## Derive the structure of a computation

### What can one result change?

Fix the primitives and available inputs. Vary one result. Require only the structure each boundary needs.

- **A value (Functor).** Lift pure postprocessing with `map: (A → B) → F A → F B`. Preserve identities
  and composition.
- **A combined answer (Applicative).** Can you describe both requests before either returns? In `Set`, seek
  a lax monoidal functor with unit `1 → F 1` and coherent natural pairings `F A × F B → F(A × B)`. Choose
  failure semantics. Fixed requests can interact: in `write A *> read A` the read can observe the write.
- **A fixed stage’s input (Hughes Arrow).** Compose stages `A ⇝ B` with `>>>` and lift pure maps with `arr`.
  `first: (A ⇝ B) → ((A × C) ⇝ (B × C))` commutes with pure maps on the `C` wire. Route sums with
  `ArrowChoice`. Expose nodes and ports to check wiring before values arrive. Targets can still vary.
- **A declared branch (Selective).** In `select: F(A + B) → F(A → B) → F B`, `Left a` needs the function;
  `Right b` permits skipping its effects. If skipping matters, require it of the interpreter.
- **The next computation (Monad).** In `bind: M A → (A → M B) → M B`, a fixed continuation can build
  different requests per result. Check both unit laws with `pure` and associativity. These structures overlap:
  the Kleisli arrows `A → M B` of a monad on `Set` also form a Hughes Arrow.

Test each rewrite including effects. Ordered logs can refute swapping; call counts can refute sharing even
when order is irrelevant. Justify batching and concurrency separately.

```text
swap:    pair x y ≈ map swap (pair y x)
share:   pair x x ≈ map Δ x                Δ(a) = (a, a)
```

### Where must planning pause?

What must a preview predict? Seek two runs indistinguishable given current observations and permissions
but requiring different predictions. Split at missing information, not every `bind`. After discovery,
can you expose fixed requests by applicative traversal? An opaque continuation can hide this independence.

A free construction lets one plan serve multiple interpreters. Each natural interpretation of a request
functor `R` into an applicative extends uniquely to an applicative morphism from `FreeAp R`. This fixes each
interpreter separately. Relate preview to execution on primitives, then show the combinators preserve that
relation. Account for failure, skipping, retries, cancellation and coalescing.

Predeclaring finite alternatives can widen the preview. Listing an effect neither guarantees nor authorizes
it. Separate authority to discover, approve and execute. Enforce the grant and its validity conditions at
the effect, e.g. by a write conditional on the expected revision.

### Which effects must composition preserve?

- Keep **(trace, successor)** pairs for hidden work. If sets of possible pairs with finite traces suffice,
  use the monad `M Y = P(Trace × Y)` (`P` denotes powerset). Kleisli composition continues per pair,
  concatenates traces and takes the union. The identity returns just the empty trace paired with the input.
- Compare promised outcomes. At each observable choice, match who can choose what and compare successor states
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
implementation to their owners. No parallel ledger or mandatory review.

Read only the relevant [worked case](references/worked-cases.md) if useful.
