# What can one result change?

Fix primitives and available inputs. Vary one result. Require only the structure each boundary needs.

- **A value (Functor):** lift pure postprocessing with `map: (A → B) → F A → F B`. Preserve identities
  and composition.
- **A combined answer (Applicative):** can you describe both requests before either returns? In `Set` seek
  a lax monoidal functor with unit `1 → F 1` and coherent natural pairings `F A × F B → F(A × B)`. Choose
  failure semantics. Fixed requests can interact: in `write A *> read A` the read can observe the write.
- **A fixed stage’s input (Hughes Arrow):** compose stages `A ⇝ B` with `>>>` and lift pure maps with `arr`.
  `first: (A ⇝ B) → ((A × C) ⇝ (B × C))` commutes with pure maps on the `C` wire. Route sums with
  `ArrowChoice`. Expose nodes and ports to check wiring before values arrive. Targets can still vary.
- **A declared branch (Selective):** in `select: F(A + B) → F(A → B) → F B`, `Left a` needs the function;
  `Right b` permits skipping its effects. If skipping matters, require it of the interpreter.
- **The next computation (Monad):** in `bind: M A → (A → M B) → M B` a fixed continuation can build
  different requests per result. Check both unit laws with `pure` and associativity. These structures overlap:
  Kleisli arrows `A → M B` of a monad on `Set` also form a Hughes Arrow.

Test each rewrite including effects. Ordered logs can refute swapping; call counts can refute sharing even when
order is irrelevant. Justify batching and concurrency separately.

```text
swap:    pair x y ≈ map swap (pair y x)
share:   pair x x ≈ map Δ x                Δ(a) = (a, a)
```

## Where must planning pause?

What must a preview predict? Seek two runs indistinguishable given current observations and permissions
but requiring different predictions. Split at missing information, not every `bind`. After discovery,
can applicative traversal expose fixed requests? Opaque continuations can hide independence.

One plan can serve multiple interpreters. Each natural interpretation of request functor `R` into an
applicative extends uniquely to an applicative morphism from `FreeAp R`. This fixes each interpreter
separately. Relate preview to execution on primitives, then show combinators preserve that relation.
Account for failure, skipping, retries, cancellation and coalescing.

Predeclaring finite alternatives can widen preview. Listing an effect neither guarantees nor authorizes it.
Separate authority to discover, approve and execute. Enforce grant and validity at the effect, e.g. write
conditionally on expected revision.

## Preserving effects

- Keep **(trace, successor)** pairs for hidden work. If sets of possible pairs with finite traces suffice,
  use monad `M Y = P(Trace × Y)` (`P` denotes powerset). Kleisli composition continues per pair, concatenates
  traces and takes the union. Identity returns just the empty trace paired with the input.
- Compare promised outcomes. At each observable choice match who can choose what and compare successors under
  the required relation. Compare required distributions, not just possibilities. Preserve required
  progress under refinement.
- Tag outcomes permitting different next steps: refusal, uncertain effect or confirmed completion.
  Idempotent updates needn't be safe to retry.
- **Approval across steps:** derive remaining permission from original consent and confirmed outcomes.
  Assess feasibility separately. State when to continue and what to do otherwise.
