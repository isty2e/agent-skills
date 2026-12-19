# Constructions from required maps

Yoneda perspective: what must maps from or to each test object `T` encode for **any** solution? How do
these data vary with `T`? What represents that functor, if anything?

## Maps in: ask for a limit

Outputs `A` and `B` must share a revision via `r: A → V` and `s: B → V`. Solve for `P`:

```text
Hom(T, P) ≅ { (u: T → A, v: T → B) | r ∘ u = s ∘ v }
```

At `T = P` identity yields both projections. Each compatible pair must arise from a unique `T → P`
followed by both projections.
Check naturality by precomposing with any `T′ → T`. This specifies the **pullback** `A ×_V B`. Drop the
equation for a product.

In `Set` try singleton `T`. Identical projections with different cache hints violate uniqueness. Keep hints
internal unless callers need them; then add that observation.

A limit is a **terminal cone**: every compatible producer maps uniquely into it preserving outputs. In `Set`
take tuples satisfying all compatibility equations.

## Maps out: ask for a colimit

A colimit is an **initial cocone**: compatible handlers induce a unique map out. For `A ← K → B` must handlers
agree on `K`? If so seek the **pushout**. In `Set` take tagged inputs (coproduct) modulo equivalence generated
by the diagram. Dispatch by tag descends iff handlers agree on identified inputs. Correspondence needn't
mean identity; keep observable links.

## Domains and bounds

- Where do parallel arrows agree? Seek their **equalizer**. Every input map making them equal factors uniquely
  through it. For a permitted relation, pull it back along the pair instead.
- For monotone `L` between posets seek a **right adjoint** `R`: `L(x) ≤ y` iff `x ≤ R(y)`. Derive `R(y)` as the
  greatest `x` with `L(x) ≤ y`. Dually `L(x)` is the least `y` with `x ≤ R(y)`. Check existence.

Recheck allowed maps in other structures. To claim universality, construct the map in the chosen direction
for an arbitrary solution and prove uniqueness from the diagram. This fixes structure up to isomorphism,
not cost or representation. Otherwise compare viable alternatives directly.

## Which distinctions can a view discard?

For [exact reads](../SKILL.md#derive-an-arrow-by-factorization) in `Set`, `p` onto its image is the coequalizer
of its kernel pair `X ×_S X ⇉ X`. Hence `q` factors through `p` iff it equalizes that pair.

Let `E` be the equivalence closure of required identities. `ker p` relates inputs with equal views. Take
sufficient views respecting `E` as objects; arrows `p → p′` are maps `m` with `m ∘ p = p′`. Seek both bounds:

```text
E ⊆ ker p ⊆ ker q           X/E  →  image(p)  →  X/ker q
                           [x]  ↦    p(x)    ↦    [x]
```

`E ⊈ ker q` rules out such views. Otherwise `X/E` merges only forced pairs (initial); `X/ker q` is coarsest
for these reads (terminal), not necessarily cheapest. Propagate all forced equalities together. Deterministic
operations on views alone must give equal projected results on equal views. Report any collapse of protected
distinctions.
