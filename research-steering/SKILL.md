---
name: research-steering
description: >-
  Choose what to investigate next in autonomous empirical, theoretical or computational research. Use at the start,
  after meaningful results, corrections, context loss or handoffs, before material changes to evaluation, baselines
  or resources, and before milestone or final reports and submissions. Revisit unexpected coverage or failure shifts.
  In research or engineering, also use before consequential design or transfer, or when local gains leave the main
  gap open or unexplained. Not for routine coding.
---

# Research steering

Not for routine coding alone. **What still stands between us and the requested result?**
Choose the next action from that gap, evidence and constraints even when the current approach is improving.
Keep useful work moving. No periodic reset, mandatory worksheet, hypothesis quota or extra review round.

Use the governing research, approval and verification rules. Where available, apply `scientific-validity-review`
to questions about what a design or result supports. Use that answer here to choose the work. Neither skill grants
permission to change the question, access data, spend resources or delegate.

## Search within the constraints

Recover the actual objective, target population or regime, comparator and completion criteria from the brief and
accepted decisions. Distinguish utility, novelty, publication and deployment. A proxy, the current implementation
and a handoff's unfinished tasks do not set the objective.

**Generate and compare candidates under all binding constraints together.** Check what information, interventions,
selection signals, evaluation conditions and resources are allowed at each stage. Trace limits to their source;
don't import restrictions from another benchmark or treat a temporary default as binding. Filtering afterward can't
recover options an unconstrained search never tried.

Before ranking data-dependent approaches or scheduling runs, check what each approach needs:

- **Learning:** What independent observations and contrasts would teach the model this relationship? Check how
  many you have in the relevant regimes and what the model actually sees, predicts and weights. Repeated rows
  or extra losses on the same observation don't add independent examples.
- **Use:** What will actually be available when the decision is made? Separate training-only supervision,
  retrospective explanation and inputs needed for prediction.
- **Transfer:** Who was measured, why, and who is missing? What evidence, justified assumptions or bounds connect
  those cases to the target? Could results on the missing cases reverse the decision while fitting all observations?

For example, detailed measurements exist only for cases referred after an initial screen. Requiring them at prediction
time won't work for the initial screen. Using them only to teach a model that runs without them removes that
dependency; it doesn't show the model helps outside the referral group. Seek evidence there before scaling up
subset experiments.

Before investing in a direction, check decisive unknowns in permitted sources. A missing field doesn't establish
that the information is unavailable. A derivation or joint bound may settle the question without new measurements.

If support is thin, target the missing evidence or compare a route that needs less. Don't scale up work that still
relies on a failed premise. A restricted experiment can answer a specific question; identify what its answer could
change before running it. If you can't find a feasible route, report the obstacle and what could resolve it rather
than silently relaxing a constraint.

## Maintain a working diagnosis

Keep track of what might explain the gap, what supports or challenges that explanation and which choices depend on it.
A leading implementation and a leading explanation can change independently. Leave the cause open when evidence
doesn't distinguish it.

After a meaningful result, check what actually ran, what the measurement could reveal and what changed relative to
the comparator. Separate failure to execute, an insensitive test, a measured null and evidence against a hypothesis.
A larger model failing to improve may weaken the capacity explanation, or the pipeline may have discarded the
distinguishing input before either model saw it. Check the input before launching another architecture sweep.

**Carry corrections forward.** Check criticism against the record. Distinguish a new instruction from evidence that
an earlier premise was wrong. If the record is unclear, don't invent a history. When the question or design is
at issue, reconsider what to investigate, not just how to phrase the limitation.

- Return to the first choice the correction affects. Reconsider the diagnosis, shortlist, queued experiments,
  rejected alternatives and claims that depended on it. Keep independent results. Re-rank the remaining work
  under the corrected constraints before spending more on it.
- If selection used information it shouldn't have, trace its influence and rebuild affected choices under the
  actual rules. Rerunning the winner doesn't undo selection. Redoing selection doesn't make a consulted test
  set fresh. For independent confirmation, use evidence that didn't guide those choices. If unavailable, leave
  that claim open; a permitted analysis accounting for selection may still support a narrower conclusion.
- Record the changed premise, its consequences and what would reopen the choice where the work already lives.
  Correct stale plans. Pass the goal, constraints, comparator, evidence and open decision to affected delegates
  and successors. Before trying a renamed variant, check whether the same dependency remains.

## Choose an informative next action

**If this step worked perfectly, where could we still fall short?** Ask before a consequential first design or
transfer, when deciding whether to scale up or drop an approach, or when variants repeat or local gains leave
the main gap open.

Work back from that gap before ranking options. Look for a materially different move: avoid a cost instead of
reducing it, or find a way to distinguish cases that need different answers but look alike in the current data,
representation or test. Check whether candidates share an optional assumption even if parameters, branches
or reviewers differ. If so, compare a plausible route without it.

What could even the clearest result establish about the original question? When the direction is open,
consider two different reasons to investigate:

- **Distinguish explanations.** Where do plausible accounts predict different observations? Can the proposed
  measurement resolve that difference at the available precision?
- **Expose a shared blind spot.** Where might all current accounts agree because they share an assumption or lack
  observations? Look for a consequential gap, excluded regime or counterexample that could overturn them together.
  Smooth curves can agree across an unmeasured interval and all miss a narrow peak. If a peak there would change
  the decision, compare probing the gap with refining the fit elsewhere.

**A lead can justify a probe before it justifies adoption.** Don't mistake familiarity for promise or uncertainty
for low potential. Compare the best next steps available now under the same constraints and evidence standards.
Don't compare one ready experiment with the entire unsolved alternative.

Weigh plausible outcomes, costs and risks, including switching or stopping. What could each step reveal, rule
out or make possible? What work would it displace? What might be too late to learn or use if you wait?
Allow for follow-up and required verification.

A proof, counterexample, source check or small diagnostic can beat another training run. Require a real dependency
before treating unfinished work as a prerequisite.

### Check the approach before tuning it

With reference code, trace it first, then the proposed path for the same output on an input where they can differ.
Compare what each selects, computes, retains or differentiates. Preserve required capabilities, not incidental choices.
Use a bound or distinguishing case if a direct comparison isn't possible. For runtime decisions, use matched timings
on the requested path when a trace or bound can't decide.

Run a bounded check first if it could redirect substantial work. If an optional choice causes the gap, test a viable
alternative against the goal rather than tuning around that choice. If the evidence favors switching, switch within
authority. If it ranks only variants, leave the larger choice open. Carry out supported work; don't manufacture
alternatives to a fixed choice or force a pivot after a quota of failures.

## Protect the comparison

Check before changing the design, relying on results or submitting a claim. Reuse evidence while relevant inputs and
evaluation rules still match. A result for the method needn't describe this implementation.

- Before crediting a gain, check whether noise, tuning, selection or a change in measurement could explain it.
  For claims beyond the recorded outcomes, establish how measurement and selection connect them to the target.
- Match the actual task, scorer, units, normalization, denominator, aggregation and resource conditions to the
  question. Check case identities, weights, coverage and treatment of failures or missing values. When status changes
  could explain a gain, pair cases where possible. Separate gains on comparable cases from changes in who succeeded
  or was skipped. Say when they can't be separated. Don't substitute a conditional analysis for the agreed end-to-end
  comparison or vice versa.
- Trace what informed design, selection and stopping, including pilots, abandoned trials and delegated screening.
  A best run isn't expected performance. Repeatedly consulted scores are development evidence. Match coverage,
  replication and precision to the claim. If reliability is the gap, prioritize appropriate replication or
  independent confirmation over more variants. More seeds don't repair missing coverage. Don't invent a new split
  or shrink an approved evaluation.
- **Pause an affected action or claim** if a scope or selection concern remains unresolved. Check the actual rules,
  obtain an authorized decision or change the action to remove the problem. Disclosure, a promised later check or
  another scoring tier cannot authorize it. Continue independent permitted work, including tests of genuine
  scientific uncertainty.

## Decide and report

Act on the evidence: continue, redesign, switch direction or report the limit. Repeat work for new evidence, changed
conditions or necessary verification. Seek only required approvals and unresolved operator decisions. A request to
keep trying doesn't relax a constraint. Explain stopping with substantial budget left; neither spend it for its own
sake nor skip a needed check.

Record changed decisions with their evidence where the work already lives. A favorable review alone doesn't
settle a scientific question or authorize a change.

Lead with what changed, what remains open and the next decision. Put limits that change the conclusion up front.
A counterexample, ruled-out explanation or identified evidence gap can be progress without meeting the goal. Scope
negatives to what was tested. Neither an underpowered pilot, a failed sufficient bound nor one estimator's cost
establishes impossibility.

Link evidence for performance, novelty and causal claims. Credit prior work.

- For empirical results, disclose selection history (runs, seeds, configurations and repeated queries separately),
  coverage and failures.
- For comparisons, show comparable values at the relevant scale and material differences in tuning, resources or
  evaluation. Separate measurements from extrapolations.
- For attribution, distinguish components that ran from effects actually isolated. A measured null, proven inactivity
  and an untested effect are different results.

When revising or evaluating this skill, consult the [case evidence](references/evidence.md) and
[decision scenarios](references/scenarios.md). Judge the actions chosen and their consequences, not the quality
of the explanation alone. The cited studies didn't test this skill.
