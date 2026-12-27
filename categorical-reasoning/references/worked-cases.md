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

## One setting, two defaults

Two clients read a timeout in seconds. A defaults to 10 and B to 30. Both honor any supplied value.
Each client sees the request only through the shared parser's output.

| Input | A | B |
| --- | --- | --- |
| Omitted | 10 | 30 |
| Explicit 10 | 10 | 10 |
| Explicit 30 | 30 | 30 |

Rows 1 and 2 rule out recovering B's answer from A's. Rows 1 and 3 rule out the reverse. Neither
counterexample rules out a shared parser.

In `Set`, let `X` be the valid requests and `T` the allowed timeouts. Parse once with `p: X → 1 + T`,
where `1` marks omission. The coproduct gives a unique handler that uses `d: 1 → T` for omission
and leaves supplied values unchanged:

```text
resolve_d = [d, id_T] : 1 + T → T
q_A = resolve_10 ∘ p
q_B = resolve_30 ∘ p
```

For every supplied `t` the pair of answers is `(t, t)`. Only omission gives `(10, 30)`. So the two reads
together require exactly the distinctions in `1 + T`. A nullable field suffices if `null` represents only
omission. If explicit `null` disables the timeout, give it a distinct case.

Sharing `p` still allows two copies of the resolution rule. No `f: 1 + T → T` can resolve omission for
both clients from `p(x)` alone. Instead share `resolve(p(x), d) = resolve_d(p(x))`. Each client supplies
its own default; the resolver needn't infer it from the caller.

With just 10 and 30, even `d` identifies the caller. On omission, “10 if `d = 10`, else 30” fits.
Now suppose A switches to an allowed default of 20. Only A's answer on omission should change, to 20.
The shortcut gives 30.

## What survives a recording?

Every launch has a command `c: Launch → Command`. The recorder `r: Launch → Record` may omit it.
Two different commands can leave the same record. Exact replay would require different answers for
the same missing command field. No total `recover` satisfies `recover ∘ r = c`.
Making the command optional on the launch itself would admit invalid launches.

In `Set`, for each exact observation `q: Launch → Y`, find the largest domain for recovery from the record alone.
Range over **all** launches allowed by the contract, not just those seen in a sample:

```text
D_q = { s in image(r) | { q(x) | r(x) = s } is a singleton }
```

Return `Some` of the unique answer on `D_q` and `None` on `image(r) ∖ D_q`, where any choice fails for
some possible launch. Check feasibility and permission separately.

For total `f: Command → Y`, the image of a singleton is a singleton, so `D_c ⊆ D_(f ∘ c)`. Let `f`
extract the program token and suppose the recorder keeps only that token. `git status` and `git diff`
leave `git`; `hg status` and `hg diff` leave `hg`. Full command recovery returns `None` for both records.
Reading the program token directly distinguishes them.

Now consider a log that identifies each call as a launch or a file read. A launch can retain its command
and exit code independently. At fixed width, let `fit` omit commands too wide to display:

```text
Row = Run(Option[Command] × Option[ExitCode]) + Read(Option[Path])
fit : Command → Option[Text]
preview(Run(command, exit)) = join(map fit command) = bind command fit
preview(Read(path))         = None
```

- **Action.** `Run(None, None)` and `Read(None)` have different tags even with every detail missing.
  Three optional fields without a tag lose that distinction and admit a command alongside a read path.
  If a complete log records five launches but only three commands, count five launches.
- **Outcome.** Requiring a complete pair loses the exit code in `Run(None, Some(7))`. A visible command
  alone establishes no exit code.
- **Preview.** `map fit` yields `None` for a missing command and `Some(None)` for one too wide to show.
  Flattening is valid for drawing the preview. Neither “Is the command known?” nor “Was this a launch?”
  can be answered from the preview alone.
- **Action selected by input.** Let a session request send supplied text or poll when text is omitted.
  A lost request (`None`) and a retained request with no text (`Some(None)`) both flatten to `None`.
  Only the second establishes a poll. Resolve the action before flattening `Option[Option[Text]]`.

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

## Undo depth and saved text

Like the [countdown](#state-for-future-operations-in-a-simulator), ask what shows after `k` steps. There
one threshold determines every answer. Here extend the [editor](../SKILL.md#derive-state-from-histories)
with linear undo. Each edit counts, even a repeated value. Undo reverses the latest outstanding edit;
it visibly refuses without change when none remains. No redo. Allow arbitrarily long finite sessions
without dropping older undo steps.

Let `d` be the number of outstanding edits. For `0 ≤ k ≤ d`, `uₖ(h)` is the display after `k` undos
from history `h`. Start with `d = 0` and `u₀ = opened text`. Using the depth **before** each request:

```text
edit x:   u₀(h · edit x) = x     uₖ₊₁(h · edit x) = uₖ(h)   for 0 ≤ k ≤ d
undo:     uₖ(h · undo) = uₖ₊₁(h)                            for 0 ≤ k < d
```

For display, edit and undo the answers form a nonempty sequence, newest first. Prepend on edit;
drop the head on successful undo. Values separate at their first differing depth; lengths separate by
refusal even for `[A]` versus `[A, A]`. Iteration alone specifies neither update. Snapshots, deltas or a
version chain can implement the same behavior. Check retention rights and cost; never silently cap depth.

**Try another operation.** Save preserves the undo sequence; undo preserves saved text. Compare:

```text
open A → edit B → save → undo     [A]    saved B
open A                            [A]    saved A
```

Every undo observation agrees, yet restore must show `B` versus `A`. A pointer into the surviving
sequence cannot always recover the saved text. For a complete example let restore reset the sequence
to `[saved text]`. Treating restore as an edit instead would prepend that text. `restore → undo` exposes
the difference; use the contract to choose.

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

## Discover, preview, execute

A manifest lists paths to read. Assume total parsing. For a known finite list build `traverse request paths`
in the free applicative over `R`. Give two natural interpretations of a request:

```text
R X = Path × (Bytes → X)               request p lifts (p, id)
App(FreeAp R, G) ≅ Nat(R, U G)         U forgets applicative structure

preview: (p, k) ↦ [p]                  Const [Path], concatenate in order
run:     (p, k) ↦ map k (read p)       apply k to bytes on success
```

Assume one attempt per reached request, left to right, stopping on failure. Attempted paths equal the
preview on success and form a prefix on failure, including duplicates. `pure` logs nothing. A read logs
its path. Pairing appends the second log only if the first computation succeeds.

Here the plan can be the parsed list. Preview it, then use a `for` loop over the approved paths in order,
stopping at the first read error.

- **Wiring vs targets.** With `fetch: Path ⇝ Bytes`, `fetch >>> arr parsePath >>> fetch` has fixed stages.
  Two possible contents of the first file can demand different second paths. No exact target list factors
  through the first path alone.
- **Discovery.** Bind the manifest read to a continuation that parses the paths and interprets the traversal.
  For fixed requests, expose `request A *> request B` rather than hiding the second in a continuation
  that ignores its input.
- **Why not interpret every bind in `Const [Path]`?** By naturality at maps from a singleton, any `pure`
  into a constant functor is constant. Then `bind (pure a) k` cannot depend on `a`, but left identity
  requires `k a`. Try `k False = []`, `k True = [p]`. This rules out a general monad structure, not an
  exact preview for a particular program.
- **Approval.** Approval for `[A, B]` alone excludes rediscovered `[A, C]`. Discover only as authorized.
  Use the approved plan while valid or check the new one against the grant. Paths do not fix content.
- **Selective.** Suppose a cache miss triggers a paid lookup. A conservative preview includes this possible
  charge. If hits must be free, test for no charge on a hit even when the cache check itself has effects.
  Eager and short-circuiting interpreters can return the same value but bill differently.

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
- Combining deletion previews by union would require `last` to be a monoid homomorphism for union.
  Collect logical removals by union, then apply `last` once. Read relevant unselected uses without gaining
  permission to change them. Deletion depends on operation, current ownership and content. The law does not
  authorize retries.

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
