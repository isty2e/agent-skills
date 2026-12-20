# Partial information

Fix other inputs per required answer `Y`. In `Set` a total consumer of `Option[T] = 1 + T` needs two branches:

```text
Hom(1 + T, Y) ≅ Hom(1, Y) × Hom(T, Y)
                 on None     on Some
```

Given the `Some` branch, what **one** answer covers every reachable `None`? “Is the command known?” can
return `false`. Exact replay can't invent a command. Only allow defaults, refusal or skipping per contract.
No common answer? Seek evidence, distinguish cases or check whether use requires `Some`.

## Recovery

Can valid `x ∈ X` lack a `T`? If every `x` determines one, keep `t: X → T` total.
A [record](worked-cases.md#what-survives-a-recording) `s ∈ S` of `x` may support only a partial read `S ⇀ T`.
Specify **where** defined (`i: D ↪ S`) and **what** it returns (`d: D → T`). In `Set` the unique `p` making
this square a [pullback](constructions.md#maps-in-ask-for-a-limit) encodes both:

```text
D ──d──→ T
│        │
i        Some
↓        ↓
S ──p──→ Option[T]
```

`p` returns `None` exactly outside `D`. Caller `u: U → S` always needs the value? Solve `u = i ∘ v`. Supply
`d ∘ v: U → T` without fallback or find a call outside `D`. For exact agreement compare domains too:
checking values only where both paths succeed accepts a path always returning `None`.

For `r: X → S` find the largest exact recovery domain **per observation**. In `Set`, recovering `t` suffices
to recover `f ∘ t` for total `f: T → Y`, not conversely in general. Try answering from the record before
requiring the full value.

## Composition boundaries

- **Ingress:** declared? Supplied? Establishes a value for this subject? Test valid `0`, `false` and empty
  values. Derive the sum of distinct alternatives first. Within each, normalize independently missing facts
  into separate options. Only a compatible pair constitutes a fact? Try `Option[A ×_V B]` for shared revision
  `V`. Remove all optional details. Which alternatives must remain distinct?
- **Egress:** can this caller use or display the value? Derive each answer from just its dependencies.
  `zip: Option[A] × Option[B] → Option[A × B]` intersects domains. Even for required `A`, packing
  `A × Option[B]` this way sends every `(a, None)` to `None`. Vary `a`: must any answer change?
- **Composition:** mapping a partial use over a partial read gives `Option[Option[U]]`. Flattening with `join`
  identifies `None` (no value) with `Some(None)` (present but unusable here). Which answers
  [factor through](../SKILL.md#derive-an-arrow-by-factorization) `join`? An exact read of `E + U` factors
  through `E + U → 1 + U` iff it agrees on all reachable reasons in `E`, e.g. omission, explicit `null` or
  rejection.
