---
name: categorical-reasoning
description: >-
  Use category theory by default for nontrivial design, implementation, debugging, review, refactoring,
  optimization and test design. Derive operations, fields and transitions from behavior. Find lost
  distinctions and test when computations can be shared, combined, reordered, deferred or resumed.
license: MIT
---

# Categorical Reasoning

What must someone be able to tell apart, rely on or do next? Choose an entry point, not a checklist.

- **Design or implement:** derive the objects and arrows a caller needs before choosing fields or functions.
- **Debug:** could the available facts suffice? Trace the first lost distinction or misuse of surviving facts.
- **Review or test:** try to make a wrong model pass the obvious checks. What would expose it?
- **Refactor or optimize:** which paths must agree, including effects? What would make a failed rewrite valid?

Preserve required laws in idiomatic code. No required library, functional style or separate type per construction.

## Discover the laws

Trace a supported use without assuming the proposed API. Work back from a caller's decision to the questions
it requires. Work forward from an event to what others can observe or attempt next. Who else can act in
between? What can change without a call? Look for missing operations and required refusals.

When deciding what can be treated as the same, try both directions:

- **Different paths, same obligation.** Vary a fact that should not matter. Which observations must still
  agree? Equality at one boundary need not extend to the internal state.
- **Same appearance, different obligations.** Hold a tempting key, value or verdict fixed. Change the subject,
  evidence or timing. Try the same further requests. Permission to take a step can itself distinguish
  the paths. Independent facts can coincide; try changing just one.

Name the promise behind each law. Fix scope, revision, policy, observation time, capabilities and prior
effects. Include observable errors, missing evidence, order and multiplicity. State permitted variation and
any refinement direction. Distinguish permission to vary from silence. For unresolved choices show a case
where the answers differ. Counterexamples can rule out designs, never set requirements.

Name sources, targets and what the arrows preserve. If sketching paths, leave unknowns blank. Check the
laws you use, including identities, closure and associativity when relying on a category structure.

```text
X ──f──→ Y           b ∘ f ≈ g ∘ a
│        │
a        b           ≈ compares promised observations at B
↓        ↓
A ──g──→ B
```

## Derive state from histories

Answer from the history before proposing fields. What establishes each fact? When is it last needed?
Which events change, invalidate or preserve it? If two facts must change together, what couples them?

Which reads or requests become available or expire together? For mutually exclusive phases, try one
case per phase. Derive the facts each needs and what must survive a transition. Keep independently
varying lifecycles separate.

Precompose a read `q` with a deterministic step `a`: derive `q ∘ step_a` where defined, without running it.
Given the step's inputs, can that read [factor through](#derive-an-arrow-by-factorization) the proposed
view? Check when the request is enabled, what it reports or does, and what remains possible after refusal.

**Derive the structure of a family of reads.** For observations indexed by depth, key, time or scope,
which answers can vary independently? What constrains the rest? Derive how a step changes the answers
and where they are defined. Try one rule for an arbitrary index. Test what suffices for one family
against the others. [Countdown and undo](references/worked-cases.md#undo-depth-and-saved-text) both use
depth; one threshold describes every expiry read, but past edits can carry independent values.

**Editor.** Open saved text, edit the buffer, save or restore the last saved text. Assume sequential,
successful operations and no other writer. Let `w(h)` be the displayed text after history `h`. Editing to
`x` makes it `x`; saving leaves it unchanged. Appending restore exposes a second read: the saved text
`s(h) = w(h · restore)`.

```text
history h                          w(h)   s(h)
open A → edit B → save → edit C      C      B
open A → edit C                      C      A
open B → edit C                      C      B
```

Even `(original, current)` merges the first two histories. The first and third must agree on restore.
Now repeat for `s`: edits preserve it, save sets it to `w`, restore preserves it. This closes the updates:

```text
                   open x    edit to x    save     restore
next (w, s)        (x, x)     (x, s)     (w, w)    (s, s)
```

Checking only `w = s` afterward misses a restore that saves instead. In the first row, check for `B`.

Now hide the history. Try dropping a field. Can the actor still answer from the remaining fields, explicit inputs
and authorized lookups **at the time of use**? If not, seek two histories that look alike but need incompatible
answers. Repeat for new dependencies. Construct the initial view and show how to answer and step again
from each reachable successor. Examples alone cannot establish closure. A final report needs no such closure.

The editor could read `s` from storage. Add another writer: does restore mean this editor's last save
or the latest stored version? A current lookup can give the wrong answer for the former. If a save
acknowledgment is lost, what could restore return? For branching outcomes or interleavings, keep each
trace with its possible successors; see [Composition](references/composition.md#preserving-effects).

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
  bindings with later lookups. If neither answer determines the other, derive both from evidence.
- **Shared step:** look for a common rule even when final answers differ. Fix each path's proposed inputs
  `aᵢ: Xᵢ → S` and required exact answers `rᵢ: Xᵢ → T` for that step. Include supported policy choices
  in `Xᵢ`. On the disjoint union of the `Xᵢ`, test `p(i, x) = aᵢ(x)` against `q(i, x) = rᵢ(x)`.
  Can one `f` satisfy `rᵢ = f ∘ aᵢ` for every `i`? Compare equal step inputs within and across paths.
  Conflict? Try supplying a missing fact or the owner's choice and retest. Including `i` in `p` removes
  cross-path conflicts even for unrelated rules. Don't infer another owner's policy from `i`.
  Match meaning, scope and lifetime. Where one rule is required, try replacing copies with one
  implementation. Preserve required independence, e.g. for verification. Justify merging calls or reusing
  results separately.
- **Allowed answers:** one deterministic choice per view must work for its **whole class**. Pairwise overlap
  isn't enough; reference disagreement alone refutes nothing. Check cross-class constraints separately.
  Don't quotient by numerical closeness; it needn't be transitive.
- **Handoff:** let `f` decide now, `g` later, `a` carry inputs, `b` carry answers. Are both paths available
  and legal? Must they agree? For exact reuse solve `g ∘ a = b ∘ f` or find equal handoffs needing different
  answers. Compare how long facts are needed with owner and instance lifetimes, validity, retention rights
  and authority. Try expiry or replacement with equal values. Distinguish past decisions from current answers.
  Try shortening the dependency, handing off evidence or looking it up afresh. Copying extends neither
  validity nor authority.

Construct the map or show a conflict; otherwise leave open. This test says nothing about unused values.
Check computability, authority and cost separately.

## Try to break the argument

- **Could a wrong model pass?** Merge facts, retain stale evidence, reverse a dependency or change which
  transitions are allowed. Seek a reachable violation, predicting the outcome independently of the model.
  Would the checks expose it? If every stated law still holds, look for a missing operation or observation.
- **Could a correct model fail?** Try meeting the same obligations while violating a proposed invariant.
  Success refutes its necessity across designs. This construction may still depend on it.

Reject only what the witness refutes. Did a distinction vanish, or did one rule wrongly couple decisions
despite having all the facts? Try refining the view, supplying an input, deciding earlier or changing the
rule. Retest the witness.

Keep the reason with the conclusion. When a premise or operation changes, revisit dependent conclusions,
checks and dismissed cases. Compare with a fresh derivation on the changed case. Keep independent results.

## Follow the question

Load and apply matching references as questions arise. Resolve interacting questions together.
Don't preload unrelated branches.

- [Constructions](references/constructions.md): which combinations of reads can occur? How coarse can a key be?
  Must outputs share a revision or handlers agree on overlaps? Derive structures and bounds from required maps.
- [Partial information](references/partial-information.md): can missing, rejected and unusable share a default?
  Which answers survive a partial record, `zip` or flattening nested `Option`? Remove one fact, then keep it
  but block one use.
- [Operations](references/operations.md): can a view support every next step or replace a state? Check updates,
  replay, cache reuse, transformations across contexts and parallel merges. Try a separating continuation.
- [Composition](references/composition.md): what can one result change or skip? Check wiring, dry runs,
  batching, sharing, concurrency, reordering and retries as relevant. Fixed requests can still interact.
  Preserve who chooses or acts, when, and what remains legal after failure or uncertainty.

## Return the decision

Lead with the consequence in domain terms. Give the decisive argument or counterexample and the premises
it uses. Separate contract implications, test results and open choices. Use notation when helpful.
For retained facts, show who needs and holds them through which decisions, including diagnostics and
recovery. Compare with keeping the full source where permitted.

For optimization, justify the reference independently. Compare with fresh evaluation under matched conditions,
then measure the affected path. Distinguish work saved from work shifted.

Leave product choices, representation and implementation to their owners. Use the existing discussion or
record. No parallel ledger or mandatory review.

Read only the relevant [worked case](references/worked-cases.md) if useful.
