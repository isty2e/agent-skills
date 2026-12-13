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
- Derive both from one observation. A pair suffices for both reads; explaining a miss needs item identity.

### Selection vs dependency

- Reference for focused evaluation: evaluate in full context, retain occurrences touching the focus.
  Same-scope restriction changes nothing. For `F ⊆ G`, restricting to `G` then `F` must equal restricting to `F`.
  With shared selection keys, forgetting explanations should commute with restriction. Compare occurrences
  including repeats, not just totals.
- A result on `{A, C}` may rely on a path through `B`. Dropping `B` risks losing the explanation; editing `B`
  risks invalidation despite its absence from the selection key. Do not invalidate by output filter alone.

## State for future operations in a simulator

**Countdown.** Nonnegative integer; sole read `expired(n) = (n = 0)`; tick `n := max(0, n - 1)`.
Counts 2 and 3 agree now and after one tick; only 2 expires by tick two. After `k` ticks read `n ≤ k`.
Any distinct counts separate after finitely many ticks. One bit answers now. Continued ticking needs the count
or a way to recover it. An expiry time plus a clock changes the available inputs.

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

Ordinary messages separate tools. Exclude tools, controls and bridges from message runs. Dropping a run
conflates `Read, message, Read` with `Read, Read`. Use one `|` per nonempty run, even at edges. Retain tools
and bridges in order.

```text
p(empty) = empty
p(left ++ right) = join(p(left), p(right))
join(u, v) = concatenate u and v, merging adjacent separators at the seam
```

- Only run emptiness matters. Every cut, even inside a run, joins to the same normal form. On the image of `p`,
  `join` inherits identity and associativity from concatenation.
- Group without building every message body. Search and printing need text. Keep potential bridges
  or consult the full order.
- Split a run across windows; contrast a real bridge. Compare membership and navigation with the full transcript,
  then count saved constructions on that interaction.

## Shared outputs in configuration management

Two clients share one output. Neither removal alone proposes deletion. The union of deletion previews
misses the joint outcome: no remaining use.

Removals only. Uses `U`, selections `S, T ⊆ U`, use-to-output map `p`, set image `p[A]`.

```text
combine removals:       (U ∖ S) ∖ T = U ∖ (S ∪ T)
outputs still used:     p[U ∖ S]
last-use candidates:    p[U] ∖ p[U ∖ S]
```

- Additional candidates arise exactly when `S ∪ T` covers all uses of an output but neither selection does.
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

Recover unresolved effects of the approved attempt, not a new request inferred from today’s goal.
