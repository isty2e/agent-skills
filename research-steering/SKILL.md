---
name: research-steering
description: >-
  Guide autonomous empirical, theoretical and computational research at start, when interpreting a coherent research
  unit, and before milestone/final reports or submissions. Also use after context loss or handoff, when evidence
  challenges the plan, before material evaluation, baseline or resource changes, or after unexpected coverage or
  failure-handling shifts. In research or engineering, also use before a consequential first design or transfer,
  or when local gains leave the original gap largely open or unexplained. Choose informative actions, preserve
  evaluation boundaries and avoid drift, local fixation or misleading progress claims. Not a routine coding checklist.
---

# Research Steering

Serve the operator's question without replacing domain judgment. Preserve governing experiment-design, task-management,
approval, correctness, reproducibility and verification rules.

## When To Use

Use a brief pass at research start, coherent research-unit interpretation, and before substantive milestone/final
reports or submissions. Revisit before material evaluation-definition, baseline or resource-condition changes affecting
the question/comparison, when evidence challenges the plan, or when:

- Run/code/review/report counts replace the requested outcome.
- A result gets repeated tuning/training without checking the explanation it bears on.
- An optional follow-up is easy to motivate from the last result or the tools at hand, but its bearing on the
  overarching question is unclear. This can happen even when the work is succeeding.
- Core critique gets cosmetic/minor repairs without a decision about the underlying experiment.
- Metrics, cohort, comparison or question accommodate results; evaluated cases, failure handling or coverage shift
  unexpectedly.
- Apparent method gains mainly reflect seed/run/config selection, tuning or out-of-scope changes.
- Scores repeatedly used to guide design are called independent confirmation.
- Plans proceed despite acknowledged unresolved scope/selection-validity concerns.
- Context loss/handoff disconnects the local TODO from the objective.

Anchor each pass in the accepted question and the pending action or claim, using the owning task and relevant evidence.
When choosing an action, use [Choose The Next Action](#3-choose-the-next-action) to select the evidence form and justify
it. Check consequential constraints through [Restore The Question](#1-restore-the-question). Focus steering checks on
what could change the pending action or claim; reuse unchanged decisions/checks, but check the actual action or submitted
claim. No timers, per-command ritual, mandatory form, new essay, hypothesis inventory or review campaign. Long
implementation/verification is not itself drift. Once supported and required gates satisfied, act or report.

## 1. Restore The Question

- Read the owning task, accepted decisions and relevant results. Recover the scientific/practical target, comparison,
  required coverage/completion, eligible information, permitted interventions and evidence/selection rules, including
  allowed selection signals and algorithm-only/tuning restrictions. Do not import another benchmark's restrictions.
- Correct stale derived plans from their owner, never vice versa. Trace consequential constraints to the brief,
  governing rules, authorized decisions or actual resource limits. State unclear authority/factual basis rather than
  silently enforce or discard a constraint.
- Distinguish the overarching question from the subquestion, active method or unfinished work; accepted
  objectives/constraints from diagnostic proxies, implementation defaults and temporary conditions; and utility, novelty,
  publication quality and deployment readiness.
- Do not substitute convenient quantities or supported subsets for the requested result. Bounded operation and
  completeness can require different evidence.
- Before equating quantities, excluding routes or adding prerequisites, check consequential availability/semantic
  premises through bounded inspection of eligible sources. Distinguish unknown from demonstrated absence/impossibility.
  When a decision seems to require a new measurement, estimate or assumption, check whether the constraints that
  hold in the target setting jointly imply a bound that settles it.

## 2. Assess The Evidence

- **Intervention:** identify the affected target part, actual evaluated-path execution and observability of the claimed
  effect/relevant failure. Execution alone does not establish an effect; benign inactivity/measured null is not
  automatically a defect.
- **Effective information:** when interpretation depends on objective formulation or combined representations/losses/
  stages, inspect effective conditioning, information, targets and weights, not nominal settings/row counts. Terms from
  one observation are not independent additional evidence.
- **Gains and selection:** before crediting a method gain, check method changes, selection/tuning history, scope,
  comparison, evaluated cases/coverage and measurement noise. Include evaluation-informed research selection/design/
  tuning regardless of pilot/debug labels or executor; separate history dimensions, not one N. A best run is not
  expected method performance; repeatedly consulted scores are development-conditioned, not independent confirmation
  alone.
- **Comparison:** when question/claim-relevant, check actual evaluated task, system and scorer, target quantity (relevant
  units, normalization, transforms), analysis unit, eligible cohort, denominator and aggregation against the accepted
  brief/evaluation contract, including authorized changes. A mismatched evaluation may inform another question but does not
  establish the requested result. State conditional evaluation's conditioning; do not substitute it for end-to-end
  evaluation or vice versa. Check conditions required by the question/claim, evaluated identities/weights and contractual
  failure/missingness handling in that accepted cohort. Report coverage/failures; do not silently drop cases.
  If a gain could depend on which cases succeed, fail or are skipped, use paired results when available to
  distinguish gains on cases that kept the same status from those on cases that changed status. Preserve the
  agreed comparison and state when the evidence cannot separate the two.
- **Reuse:** reuse relevant existing evidence, not only baselines, while inputs and evaluation semantics remain applicable.
  Distinguish broader method evidence from current-implementation measurements.
- **Interpretation:** separate observations/explanations; expose unresolved attribution/confounding without inventing
  causes. For claims beyond recorded observations/proxy scores, check how measurement, recording and selection support
  the link to the claimed target/population; substantiate that link or limit the claim. Neither numerical agreement nor
  accepting the metric for evaluation establishes that link alone. Distinguish retrospective/oracle explanation,
  eligible-information prediction and operational procedure; none automatically establishes the next. Useful conditional
  relations need neither universal wins nor deployment but cannot replace accepted operational objectives.
- **Limits and progress:** before declaring ineffectiveness, distinguish method limits, implementation faults, invalid
  comparisons, data/representation limits, power and tested conditions. Neither failed sufficient-bound certification nor
  one estimator's cost establishes impossibility or intrinsic cost. Informative negatives are progress; better scores
  and finished artifacts need not be.

## 3. Choose The Next Action

- **Value:** identify the unresolved question. If the proposed work gave the clearest result its design could support,
  what could we conclude about the overarching question that we cannot conclude now? If the payoff is confidence in a
  proxy or measurement, identify the inference or choice that would rely on it. A new distinction or counterexample
  can change the scientific answer without an immediate application. Weigh plausible outcomes, not just the best case;
  novelty or the ability to choose a follow-up is not itself a payoff. Necessary engineering, replication and
  verification earn their place through the result they secure.
- **Alternatives:** when direction is open, look for a promising next step from the overarching question and the
  evidence, without assuming the current line must continue. Compare plausible alternatives by what their next steps
  could each establish; do not compare a ready protocol with an entire unsolved problem. Data and tools can make a
  question feasible, but availability alone does not make it the priority. For a consequential choice or a gap that
  survives local gains, [check the approach before tuning it](#check-the-approach-before-tuning-it). Once a direction
  is supported, carry out its required work unless new evidence calls its basis into question.
- **Means:** match the gap/claim with synthesis, bounded source inspection, derivation, counterexample, controlled
  computation or empirical measurement. Analytical possibilities/cost bounds are not measured practical performance;
  informative small exact diagnostics need not scale.
- **Dependencies:** require a concrete dependency before unfinished work, optional mechanisms or other-stage uncertainty
  become prerequisites.
- **Repeated research:** identify needed new evidence or a relevant changed premise, condition or implementation;
  otherwise reuse applicable results.
- **New designs:** match coverage, replication and precision to the claim. None automatically substitutes for another
  or permits shrinking approved evaluation.
- **Unresolved claim reliability:** prioritize an appropriate permitted check over more variants, or narrow the claim:
  independent seeds or a valid held-out check, not an automatic new split or changed evaluation contract.

### Check the approach before tuning it

Use this check before committing to or transferring a method, representation or evaluation that could dominate the
cost of the requested result or change the conclusion. Return to it before more tuning when local gains leave a
material gap to the original target largely open or unexplained. Knowing *why* the gap persists does not close it.
Outside those cases, proceed with routine repairs, required checks and work shown to be closing the gap. Reuse
decisive evidence; do not invent a competing design when the choice is fixed or already meets the agreed objective.

1. Recover the requested result, scope and comparator or criterion. When a constraint rules out an alternative, trace
   it to the requirement, authorized decision or actual limit that imposes it. Passing code, a review or a handoff
   that merely repeats the choice does not make it binding.
2. Contrast the choice with a plausible route that does not inherit it, even if only one design exists. With
   reference source, trace the reference first, then the proposed or running path for the same requested output
   on an input where their work can differ. What does each select, compute, retain or differentiate? Preserve
   required capabilities; do not copy reference internals by default. Without a runnable comparison, use a bound
   or an allowed case where plausible explanations predict different results. Check whether the input, sample or
   metric conceals that difference. For a runtime decision, use matched timings on the requested path if the trace
   or bound cannot decide it.
3. If a bounded check could redirect a larger block of local work, do the check **before** that work. Keep a
   supported approach. If an optional choice causes the gap, test the smallest viable alternative against the goal;
   if supported, stop tuning around that choice and replace it or keep it only on the paths that require it. Take
   operator-owned tradeoffs to the operator with the evidence. If a change cannot yet be decided, say what
   observation would decide it and revisit when it becomes available.

Record the evidence and decision where the work already lives. Show matched results together; name missing cases,
failures or mismatched scope. If the evidence ranks only variants of one approach, report that ranking and leave the
larger choice open. Carry the original goal, comparator and open choice into any subtask that depends on them.

## 4. Decide And Act

- Continue, repair the experiment, explore differently or report within authority. Ask only for unresolved
  operator-owned choices or required approval.
- Record changed decisions and linked evidence, including already-authorized delegated screening history, with the
  existing owner. Do not create a second ledger or reopen reviews without changed inputs.
- Keep unknown mechanisms unknown.
- If tested in-scope ideas fail, report the scoped negative/unresolved result. Do not salvage scores through
  selection/scope loopholes or claim all possible approaches failed.

### Recognized-risk tripwire

Pause an action with an acknowledged unresolved scope/selection concern. Resolve it only through:

- Permission for that action/claim in the actual brief/evaluation contract;
- An authorized operator decision; or
- An actual change removing the identified effect from the action/claim.

Remaining actions must still be permitted; revising a claim grants no authority. Promised later checks, another scoring
tier, compensation reasoning or disclosure alone do not resolve the concern. Otherwise seek the decision or do not
proceed; continue independent authorized work where possible. Scientific uncertainty alone is not an authority/
evaluation-validity violation; authorized experiments may investigate it.

## Boundaries

- **Exploration:** do not force pivots after a failure quota or broadly reject an approach from an underpowered probe.
  Scope negatives and apply comparable evidence standards to incumbents/alternatives. Known baselines may answer
  utility; novelty is not the default. Honest negatives remain reportable below a success bar.
- **Stopping and resources:** explain stopping with substantial approved resources left: answered question, supported
  scoped claim, a plausible next action lacking justification/feasibility, or a stopping constraint. No proof exhausting
  future experiments or duty to spend unused resources; do not skip needed confidence checks. Respect explicit limits,
  invent no budgets/constraints, and report unresolved questions. Resource limits stop execution, not scientific
  possibility.
- **Critique:** reviewer accept/reject scores are neither scientific evidence nor permission to change goals/cohort/
  criteria/budget. Check criticism of past actions/reports/decisions against the record; if it is missing or ambiguous,
  say so rather than concede or deny. Correct the specific claim, recommendation or priority defeated by valid criticism;
  preserve supported findings and worthwhile diagnostics. Past facts come from the record; authorized current decisions
  govern what applies next. For question/design adequacy criticism, revisit the question and pending action, not only
  within-design robustness or limitation wording. Retain justified action; criticism need not force a pivot. A narrower
  claim does not complete an unmet broader objective. Answer valid criticism with evidence, redesign or a transparent
  scoped/unresolved claim, not cosmetic wording.
- **Process:** honor governing rules and reuse applicable checks; slowness is no waiver. Keep the existing owner. Do not
  multiply receipts, automatic reviewers, routine re-approval requests, context resets or tooling/instruction changes;
  each needs its own authority and evidence.

## Reporting And Limits

Lead with **what, if anything, changed relative to prior evidence / what remains unestablished / next decision**. Identify
updates to the answer, uncertainty, live alternatives or verification/replication confidence.
Preserve what scoped results, including informative negatives, establish even when the overarching answer is unchanged
or unresolved. Neither inflate significance nor dismiss diagnostic, engineering or verification value.

When magnitude affects the decision, relate effects to the target/workload scale; distinguish measured effects from
extrapolations depending on assumed workload/target values. Put conclusion-changing qualifiers in the headline; group
other limits without obscuring it. State decision-relevant unknowns and limit claims, never conceal or invent. Link
evidence; distinguish utility, novelty, uncertainty and resource constraints when relevant.

For actual performance/novelty/causal claims, disclose relevant:

- **Selection:** known run/seed/config counts, repeated split queries and evaluation-guided design changes, including
  metric-informed pilot/debug and delegated screening. Separate dimensions and state gaps; distinguish checkpoint
  selection, best-of-N and aggregates.
- **Comparison:** brief/evaluation departures, claim-relevant resource/tuning/pipeline differences, baseline reuse
  validity, evaluated-set identities/weights, coverage and failure/missingness handling. When comparison-relevant,
  identify method composition, selection objective and normalization/aggregation weights. Show comparable baseline and
  method values, not relative gains alone.
- **Provenance:** credit prior methods informing the idea without implying independent novelty.
- **Active submitted components and ablations:** verified evaluated-path execution, supported effects, measured nulls,
  demonstrable inertness and untested/unisolated effects. Execution alone does not establish contribution; neither do
  descriptions. A null alone does not prove inertness.

[Case evidence](references/evidence.md) motivates the skill; efficacy and GPT-specific causality remain unestablished.
[Review scenarios](references/scenarios.md) inspect interpretation, not efficacy. Consult them when revising/evaluating
the skill, not before every experiment.
