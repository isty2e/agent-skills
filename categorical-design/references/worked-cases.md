# Worked cases

Illustrative models under stated assumptions, not universal rules or implementation claims.

## Independent projections: validation and ranking

Fix scope and grading. A verdict needs full coverage and at least one assessed term. The ranking score counts
gaps and sums excesses; all measured excesses here are zero.

| Assessed terms | Gaps | Verdict | Score |
| --- | --- | --- | --- |
| 0 | 0 | No verdict | (0, 0) |
| 1 passing | 0 | Within tolerance | (0, 0) |
| 1 passing | 1 | No verdict | (1, 0) |

- Rows 1 and 2 refute `score → verdict`; 1 and 3 refute `verdict → score`.
- Derive both from one observation. The product gives the unique pairing of these reads. Explaining a miss
  also needs item identity.

### Selection vs dependency

Evaluate in full context, then retain occurrences touching the focus. Index by scopes `G → F` for `F ⊆ G`.
At each scope take sets of lists of matching occurrences, with and without explanations. Restriction defines
two functors to `Set`: same-scope restriction changes nothing; restricting via `G` then `F` equals going
straight to `F`.

- With shared selection keys, test naturality: restrict then forget explanations, or forget then restrict.
  Compare occurrences including repeats, not just totals.
- A result on `{A, C}` may rely on a path through `B`. Dropping `B` risks losing the explanation; editing `B`
  risks invalidation despite its absence from the selection key. Do not invalidate by output filter alone.

## State for future operations in a simulator

**Countdown.** Nonnegative integer; sole read `expired(n) = (n = 0)`; tick `n := max(0, n - 1)`.
Precompose the read with `k` ticks: `n ≤ k`. Reads from tick 0 through `k` distinguish exactly `min(n, k + 1)`.
Counts 2 and 3 agree now and after one tick; only 2 expires by tick two. One bit suffices now. No finite
cutoff gives a coalgebra quotient for unlimited ticks: every distinct pair eventually separates. Retain
or recover the count. An expiry time plus a clock changes the inputs.

- **Sample.** An effect records 5 at registration. Once its source becomes 17, recalculation gives `200 + 5`;
  refresh gives `200 + 17`. Resuming from current inputs silently refreshes. Keep the sample or its
  recoverable basis until refresh.
- **Listener.** Assume selection binds an instance; delivery skips retired instances and reads current values.
  Value snapshots miss edits; late key lookup can reach a replacement, valid for current-occupant delivery instead.
  Separate recipient binding, value timing and absence policy.
- **Fork.** At a legal choice compare each suffix with a fresh run from the start on identical inputs, then
  reverse branch order. A shared random-input cursor can break the second branch.
- **Merge.** Correct forks do not suffice: accumulated costs or remaining budgets can change search value
  for identical futures.

## Composable summaries for transcript grouping

Ordinary messages separate tools. Dropping them conflates `Read, message, Read` with `Read, Read`.
Start with the free monoid on events. Only run emptiness matters, so send all ordinary messages to one
idempotent `|`. Let `p` be the quotient by just these equations. Tools, controls and bridges retain their
order and separate runs. The law `|| = |` forces the seam rule:

```text
p(empty) = empty
p(left ++ right) = join(p(left), p(right))
join(u, v) = concatenate u and v, merging adjacent separators at the seam
```

- One separator per nonempty run, even at edges. Every cut, even inside a run, yields the same normal form.
  On `image(p)`, `join` inherits identity and associativity. Every monoid homomorphism sending all messages
  to a common idempotent factors uniquely through `p`.
- Group without building every message body. Search and printing need text. Keep potential bridges
  or consult the full order.
- Split a run across windows; contrast a real bridge. Compare membership and navigation with the full transcript,
  then count saved constructions on that interaction.

## Shared outputs in configuration management

Two clients share one output. Neither removal alone proposes deletion. The union of deletion previews
misses the joint outcome: no remaining use.

Removals only. Uses `U`, selections `S, T ⊆ U`, use-to-output map `p`, set image `p[A]`.
Order subsets by inclusion. Find the greatest `D ⊆ p[U]` losing every use. Restrict to `p[U]` or outputs
with no prior uses qualify vacuously. The condition on `D` gives the right adjoint of inverse image:

```text
p⁻¹[D] ⊆ S   iff   D ⊆ last(S)           p⁻¹ ⊣ last
last(S) = p[U] ∖ p[U ∖ S]
```

The surviving outputs are `p[U ∖ S]`. As a right adjoint, `last` preserves intersections but need not
preserve unions:

- `(U ∖ S) ∖ T = U ∖ (S ∪ T)`. An output lies in `last(S ∪ T)` but not `last(S) ∪ last(T)` exactly when
  `S ∪ T` covers all its uses but neither selection does.
- `p[U ∖ S] = p[U] ∖ p[S]` iff no output has both removed and surviving uses. Split outputs occur only on the left.
- Combine logical removals before deriving physical candidates. Read relevant unselected uses without
  gaining permission to change them. Deletion depends on operation, current ownership and content.
  The law does not authorize retries.

### Sequencing and choice

For nondeterministic steps `f: X → P(Trace × Y)` and `g: Y → P(Trace × Z)`, `P` denotes powerset and
`Trace` finite event sequences. Kleisli composition uses associative concatenation with empty trace as identity:

```text
(g ⋆ f)(x) = { (t ++ u, z) | (t, y) in f(x), (u, z) in g(y) }
id(x)      = { (empty, x) }
```

- **Pairing:** `{(a,s), (b,t)}` and `{(a,t), (b,s)}` have identical trace sets and state sets. If `s` next
  emits `u` and `t` emits `v`, continuing gives `{au, bv}` versus `{av, bu}`.
- **Timing:** offering `b` and `c` after `a` and preselecting one before `a` can both yield `ab` and `ac`
  with identical final states. Only the former guarantees the caller can still choose `c` after `a`.

### Approved update with prerequisite

Model `Y` as a tagged sum: end on refusal, reconcile uncertainty, recheck on confirmed completion.
Only the last branch may attempt the normal next write.

Restrict to situations `D` with confirmed prefix and current execution authority. Without authority, stop here.
Compare `f₀` (originally approved remainder after prefix) and `g₀` (fresh plan) in a common description:
targets, effects, required rights and protected data, not display text.

- Exact: **equalizer** `{d ∈ D | f₀(d) = g₀(d)}`. Unrelated edits need not matter; an extra external call does.
- Permitted deferrals `C`: **pullback** along `(f₀, g₀)`, `{d ∈ D | (f₀(d), g₀(d)) ∈ C}`. Fewer actions
  alone do not prove permission.

Every input map passing the comparison factors uniquely through the corresponding inclusion.
Recover unresolved effects of the approved attempt, not a new request inferred from today’s goal.
