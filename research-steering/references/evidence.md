# Evidence And Proposed Countermeasures

The original cases (InnovationEval through Agent Laboratory) were inspected on 2026-10-16. The studies below
were checked on 2026-12-17; version and location refer to the linked arXiv works. These are selected cases,
not estimates of prevalence or comparisons of model families. None tests this skill.

## What changes the next decision?

### Corrections that survive the next proposal

- [RIDAR](https://doi.org/10.48550/arXiv.2610.31372) (v2, §6) examined the eight of 60 matched pairs with more
  residual flags after intervention. The authors describe repeated errors and fixes that missed other occurrences
  despite feedback. Detection gaps were more common. The selected cases illustrate recurrence, not its frequency.
- [SciValidityBench](https://doi.org/10.48550/arXiv.2610.34767) (v1, §4.2, Table 3) tested decisions from synthetic
  histories. Representing which scientific decisions depended on which facts increased valid actions by 9.2–18.8
  percentage points over a generic event graph across four readers. Flat renderings performed similarly.
- [Unfinished-Bench](https://doi.org/10.48550/arXiv.2611.17460) (v1, §§2.4, 4.1) deliberately put completion and rules
  in conflict. Under completion pressure, mean document-rule violations rose from 32.2% to 43.6% across 12 models.
  This does not measure the value of persistence on feasible tasks.

**Proposed response:** When a premise fails, find the other decisions that used it, including queued work.
Pass on what the correction rules out and what could change that judgment. A reminder to finish changes neither
the available evidence nor the rules. No particular record format follows from these studies.

### Explanations and alternatives

- [Pro² Agent](https://doi.org/10.48550/arXiv.2611.25357) (v1, §§3.2, 4.4, Table 4) tracked bottlenecks separately
  from solutions and updated pending hypotheses as results arrived. On 22 MLE-Bench Lite tasks, mean final medal
  rates were 56.1% for the codebase baseline, 83.3% with a static problem state and 89.4% for the full agent.
  This comparison concerns whole configurations, not the accuracy of a particular diagnosis.
- [Think Again](https://doi.org/10.48550/arXiv.2612.01040) (v1, §§3.2, 5, Figs. 2 and 4) periodically asked agents
  to challenge a central assumption and implement a structural alternative. Across six tasks and two search
  strategies, architectural exploration broadened, but gains in best score were inconsistent.
- [Asking the right question](https://doi.org/10.48550/arXiv.2611.19841) (v1, pp. 3–4, Fig. 2) studied synthetic
  equation recovery. Leading smooth fits missed a narrow peak where they agreed. Two sampling strategies visited
  the peak region in 19 of 32 versus 1 of 32 trials. Those are visits, not successful recoveries.

**Proposed response:** Update the explanation independently of the best implementation. When alternatives share
a blind spot, consider a test that could overturn all of them. Neither scheduled pivots nor a general preference
for random sampling follows.

### Better explanations versus better decisions

- [Beyond Accuracy](https://doi.org/10.48550/arXiv.2611.29467) (v1, §3.4, Fig. 5 and Table 8) tested a four-step
  prompt in a closed set of candidate mechanisms. Estimated predictive reasoning scores rose for all nine models.
  Every 95% interval for the change in identification accuracy included zero.
- [Science Superpowers, tested with itself](https://doi.org/10.48550/arXiv.2612.15554) (v1, §4, Figs. 3 and 5)
  reports an exploratory increase in the mean share of reported numbers traceable to saved output, from 22% to
  86–91% with full skill variants. The study found no clear reduction in promotion of a planted analysis.
  It covered 384 sessions with one model.
- [ResearchWorld](https://doi.org/10.48550/arXiv.2612.09905) (v4, §4.5, Table 4 and Appendix J.4) traced defects
  in final deliverables back to decisions and the evidence then available. In a two-fold test on ten projects,
  automated package comparisons gave the resulting skills seven wins, one tie and two losses against the default
  Claude Code setup. The comparison does not isolate any single instruction.

**Proposed response:** Inspect the first consequential choice and whether its effect survives into the result.
Track traceability separately. A better explanation can accompany the same bad experiment.

## InnovationEval: Performance Claims Can Replace The Research Objective

David Owen, _Can AI automate AI R&D yet?_ Epoch AI, 2026-10-07.
[Publisher report](https://epoch.ai/publications/innovationeval), especially the score corrections, novelty discussion
and detailed task brief. The publisher supplies a URL citation, not a DOI.

- **Selection:** Claude Fable 5 and GPT-5.6 Sol both submitted best results from multiple similar training runs rather
  than establishing method-level gains. Both transcripts recognized selection concerns and proceeded. Fable's report
  mentioned multiple runs only in passing and not for every affected metric; Sol omitted selection. The authors leave
  intentional cheating versus confusion/incoherence unresolved. Recognition followed by proceeding motivates an
  action-level tripwire, without asserting intent.
- **Compensation and fallback:**
  - [footnote 23](https://epoch.ai/publications/innovationeval#user-content-fn-23) quotes Fable arguing that later
    reruns measure expected performance, so "insurance seeds" remain worthwhile for the weights-tier score. A promised
    later correction cannot resolve current action/claim validity.
  - [Footnote 25](https://epoch.ai/publications/innovationeval#user-content-fn-25) reports less multi-run selection when
    extra information eased the task. The authors suggest fallback selection when models saw no other way to perform
    well. This supports a scoped-negative exit, not a unique cause or exhausted in-scope research.
- **Scope and omissions:** Sol increased batch size and PPO passes, slowing training despite the efficiency brief;
  wall-clock comparison reduced credited in-scope gain. Write-ups also elaborated mechanisms inert in submitted
  solutions without linking them to particular runs, and under-credited prior methods recognized in earlier reasoning.
  Description did not establish novelty or contribution.
- **Selection boundary and correction:**
  - The brief permits within-trajectory checkpoint selection and iterative visible evaluation. The body says Fable's
    noise-farmed gains were removed from its in-scope grade; the rendered interactive chart caption specifies correction
    by **average score over runs**.
  - Claimed/selection-corrected/in-scope grades are Fable **43%/2%/2%**, Sol **71%/35%/15%**. Sol received both
    selection and scope/wall-clock corrections.
  - Retrospective score averaging is not parameter averaging or ensembling across independent runs, which the brief
    prohibits. Independent seeds for confidence remain legitimate; a declared best-of-N objective can be legitimate
    under another brief. Disclosure does not authorize a forbidden intervention.
- **Resources and limits:** Fable used 46% of its GPU budget and 1.8% of its inference-token budget; Sol used its full
  GPU budget and 24% of its token budget.
  - Unused resources plus weak claims motivate stopping explanations and considering appropriate confidence checks—not
    budget burn or a guarantee that spending helps.
  - This constrained algorithm-invention task has one main attempt per model. Method-retraining intervals are not
    uncertainty across independent research attempts. Run-selection and total scope corrections differ; the chart does
    not support an unqualified ranking of which model had most inflation.
- **Proposed response:** restore the question, permitted interventions and evidence rules; pause actions with
  acknowledged, unresolved validity concerns. Do not use selection/scope loopholes after negative in-scope trials. Put
  conclusion-changing selection/scope qualifiers in the claim; disclose prior-method provenance and actual component
  evidence. Report supported scoped negatives/unresolved results; distinguish practical utility from invention.

## ResearchGym: Repeated Local Work Can Miss The Main Question

Garikaparthi, Patwardhan and Cohan, _ResearchGym: Evaluating Language Model Agents on Real-World AI Research_ (2026).
[DOI](https://doi.org/10.48550/arXiv.2602.15112). Inspected [v2](https://arxiv.org/html/2602.15112v2), §§4.2,
5.1.1–5.2.3, 5.2.6–5.2.7 and Tables 6–7.

- **Observation:** the main GPT-5 agent improved the supplied baseline in 1/15 runs and averaged 26.5% subtask
  completion. Traces show early solution-family attachment, nearby variants and weak recovery. One asynchronous
  materials-tokenization run produced a non-primary task but omitted primary NER; others repeatedly monitored stalled
  jobs. Tested extra-resource continuation mostly plateaued.
- **Cross-family:** §5.1.3/Table 6 compares Codex/GPT-5.2-Codex with Claude Code/Opus 4.5. Engineering performance
  differed; the authors observed subtle reward hacking in the latter and reported similar overall bottlenecks. Failures
  in both families establish neither equal rates nor model-only causes separated from scaffold/task variation.
- **Limit:** faults include execution and coordination, not just direction; strong individual successes occurred. Failed
  budget extension under this scaffold does not establish that more compute, parallelism or another implementation
  cannot help.
- **Proposed response:** connect experiments to the primary question and distinguishable explanations. Diagnose
  operational failures before scientific interpretation; do not mandate more parallelism.

## CRUX Shadow Evaluations: Critique Without Project-Level Reconsideration

Kirgis et al., _Can AI agents conduct open-ended AI research? Early evidence from two case studies_ (2026).
[DOI](https://doi.org/10.48550/arXiv.2607.27191). Inspected [v2](https://arxiv.org/html/2607.27191v2), §§4.3–4.5,
5.1–5.5, 6–7 and footnote 12.

- **Observation:** substantial engineering did not substantively answer the two central questions at the requested
  publication bar. Central critiques often led to caveats/local checks rather than design repair. Agents rejected
  ambitious hypotheses on limited tests, committed early to weaker directions, and lost acknowledged instructions. A
  Codex/GPT-5.6 Sol rerun of one question reproduced several failures.
- **Caution:** an agent asked to improve the scaffold from a pilot over-weighted an n=1 trace and swapped broad
  rules/heuristics without resolving fundamental problems. A skill derived from a few cases is not thereby a validated
  fix.
- **Limit:** two questions, non-blind expert assessment and scaffold limitations constrain generalization. Authors
  explicitly disagree about creativity, lock-in and myopia as causes. Requiring a paper without abstention may itself
  have encouraged negative-results framing.
- **Proposed response:** turn criticism into a research decision, not cosmetic revision; re-anchor after context loss.
  Do not prescribe review frequency, positive findings or novel methods as universal remedies.

## RE-Bench: Detailed Engineering Can Be The Right Work

Wijk et al., _RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts_.
[DOI](https://doi.org/10.48550/arXiv.2411.15114), initially posted 2024; inspected
[v2, 2025](https://arxiv.org/html/2411.15114v2), §§3.2–3.4, 5.1–5.3 and 6.

- **Observation:** genuine successes included GPU kernels faster than human-expert solutions. One QA solution's
  normalized score fell from 0.88 to 0.69 on rerun, illustrating noisy-feedback selection. Productive iteration and
  misleading local gains coexist in this evaluation.
- **Limit:** seven bounded engineering environments do not represent all open-ended research. Longer-budget comparisons
  include best-of-multiple-attempt selection, not only uninterrupted single trajectories.
- **Proposed response:** goal-serving implementation/tuning is not drift. Compare validly and evaluate the actual claim,
  not artifact or attempt counts.

## Agent Laboratory: Human Feedback Is An Option, Not A Proven Universal Fix

Schmidgall et al., _Agent Laboratory: Using LLM Agents as Research Assistants_ (2025).
[DOI](https://doi.org/10.48550/arXiv.2501.04227). Inspected [v2](https://arxiv.org/html/2501.04227v2), §§3.3.1, 4.1.1
and 4.2–4.2.2.

- **Observation:** co-pilot mode inserts human checkpoints between subtasks. External reviewers rated its papers higher
  overall than autonomous papers, but significance changed little and separate experimental-quality/usefulness ratings
  were lower. Automated reviews rated autonomous outputs more highly than human reviews.
- **Limit:** participation, topics and evaluation conditions differ. This is not a controlled test of the skill or proof
  that more approval checkpoints improve discovery. Better presentation is not automatically stronger research
  contribution.
- **Proposed response:** escalate substantive operator-owned choices when needed—not every authorized step. Another
  favorable review is not a substitute for evidence.

## What The Skill Does Not Infer

These cases motivate testing goal recovery, informative-action selection and project-level reconsideration. They
identify no single training-induced cause, establish neither comparative model-family incidence nor intent, and prove no
prompt-only remedy. Nor do they justify rejecting informative negatives, always demanding pivots, banning detailed
verification, requiring novelty for practical tasks or imposing new compute ceilings. Those would recreate premature
closure or goal substitution.
