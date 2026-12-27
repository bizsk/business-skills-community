# Training exercise answer keys — READ ONLY AFTER learner attempt

**Do not disclose these evaluations, skill labels or hints at exercise launch.** Answers are grading anchors, not exact required phrasing. Credit other genuinely valid reasoning. Sometimes a defensible argument is not deductive; score on the exercise's stated objective, not agreement with tutor. Explicitly identify ambiguity rather than arbitrarily choosing an interpretation. After feedback, ask one transfer question.

## Formal/deductive

### F01
Valid by modus ponens (`active → opens`, `active` → `opens`). Premise truth stipulated, so do not ask whether a real badge ever jams as if that invalidates deduction.

### F02
Invalid affirming consequent (`online → green`, `green` does not imply `online`); countermodel green light during fault, station offline. Need a biconditional or an independent indicator for sufficiency.

### F03
Invalid denying antecedent (`nightshift → reachable`, `¬nightshift` does not imply `¬reachable`); day-shift/on-call could supply reachability.

### F04
Valid by modus tollens (`approved → registered`; `not registered`; hence `not approved`), **assuming** the conditional is truly universal. The real-world completeness concern is about premise soundness, not logical validity.

### F05
Invalid if disjunction is inclusive: A and B can both be chosen. `A ∨ B` and A permit B, do not imply not B. If policy required exactly one, an extra exclusivity premise could justify it.

### F06
Invalid quantifier swap `∀manager ∃analyst` does not imply `∃analyst ∀manager`. Model: each manager has a distinct assigned analyst, nobody covers all.

### F07
Valid: there is at least one critical system which is a server, and every server is encrypted; witness therefore encrypted. Do not disbelieve premise because encryption deployment is hard.

### F08
No failed runtime is established. Absence of a reported successful test does not entail test failure or actual failure. At most evidence/reports insufficient to confirm resilience; with better coverage or negative tests strength may change. Distinguish data gap and failure.

### F09
Valid disjunctive syllogism (`A ∨ B`, `¬A`, therefore B). `A ∨ B` needn't be exclusive for this form to work.

### F10
Invalid: P4 = no convincing evidence of productivity gain, not proven no gain; P1 allows productivity ↑ with risk unchanged. Countermodel: cost ↓, productivity ↑, risk unchanged, no convincing evidence yet, rollout defensible. P2 antecedent false. C could still be good cautious management advice if extra premises, not entailed.

### F11
Valid by modus tollens given `formal approval → documentation`, `no documentation`. Real-world missing register data would challenge premise truth, not structure.

### F12
Valid by chaining (`A→B→C` and `¬C`; then `¬B` and `¬A`). Validity depends on accurately reading requirements, not truth of actual contract.

## Evidence/epistemology

### E01
Cannot infer zero energy saving from no reliable data. Say 'effect currently unverified'; measure baseline and compare if decision depends on it. Could still recommend no expansion for precaution if policy specified.

### E02
Potential authority outside relevant expertise. Check subject-matter, forecast method, source data, incentives, independent evidence; don't assume physicist cannot contribute cross-field insights, just no decisive authority.

### E03
With 1% base rate, `P(storing | positive) = 0.9×0.01 / [0.9×0.01 + 0.1×0.99] = 0.009/0.108 ≈ 8.33%`. Reliable detection of actual faults is not high positive predictive value in low prevalence. Reward accurate formula and qualitative calibration.

### E04
Within responders 12/15 = 80%, but not all employees due self-selection, tiny n and uncertainty; general conclusion unjustified. Can describe sentiment among respondents.

### E05
No conclusion of deployment suitability solely from aggregate accuracy; base rate, confusion matrix, asymmetric harms, calibration and relevant target population required. A high score may hide poor minority-class detection.

### E06
Point estimate of +4% with interval spanning negative and positive effects does not establish robust sign; compatible with some gain and no/negative effects. Not 'proof of no effect'. Distinguish confidence interval interpretation from Bayesian probability of truth.

### E07
Publication/selection bias: reporting only positives gives upward biased impression. Need all 20 outcomes, selection mechanism and relevant comparability. Five successes not defensible unbiased estimate.

### E08
Composition/weighting effect (Simpson's paradox): increasing weight on fast, easy projects can lower aggregate average despite slower times within each group. Require stratified comparison and consistent mix.

## Causality

### C01
Post hoc timing alone doesn't establish causation; other interventions, secular trends, mix of work, regression to mean. Need comparator/counterfactual or strong design.

### C02
Self-selection/confounding: high-performing teams volunteer and would outperform anyway. Compare similar teams at baseline, randomized or quasi-experimental design where ethical and feasible.

### C03
Weather is an obvious confounder. Compare weather-normalized consumption, matched control, staggered introduction/randomized sites, difference-in-differences if parallel trends plausible; monitor for heat load and demand.

### C04
Chain availability depends on all essential components and dependencies; one service at 99.99% doesn't determine full end-to-end availability, which can be lower (or structured differently with redundancy). Define user-visible SLO, topology and correlations.

### C05
Reverse causation: profitable firms can afford innovation; common causes such as managerial quality may increase both. Correlation alone does not select direction.

### C06
Parallel-trends assumption likely violated if A already outpaced B; simple difference in post-growth is not policy effect. Need historical trend or more robust design, falsification tests and relevant controls.

### C07
Interference/SUTVA-like assumption violated by cross-team spillovers; the comparison groups are not insulated. Could estimate spillovers via clustering or redesign rather than claim pure independent treatment effect.

### C08
Throughput metric is incomplete; reopened tickets and off-system work mask quality/output. Define value-adjusted resolution rate, severity, rework, customer outcomes and denominator; avoid unverified '30% productivity' claim.

## Context and fallacies

### A01
Not automatically ad hominem. Conflict of interest directly relevant to independence; still evaluate product evidence fairly and avoid dismissing every claim solely due to source.

### A02
Overbroad fallacy accusation. Relevant qualified expert testimony with evidence is defeasible support; verify consensus, sources, transparency and limits, not reject all testimony.

### A03
False dilemma if viable pilot/limited rollout exists. Alternative strategies refute exhaustive two-choice assertion; don't treat theoretical impossible options as 'live' without evidence.

### A04
If only two options genuinely available under valid contractual constraints, no false dilemma; question whether factual premise of legal exclusivity is correct if external verification requested.

### A05
A chain of empirically supported causal steps is not automatically a slippery-slope fallacy. Check rates, denominators, confounding, relevance of thresholds and final inference, avoiding binary label.

### A06
Popularity is relevant evidence for interoperability / network effects here, not proof of truth. Fallacy label would be misplaced given objective; do not overclaim protocol quality.

### A07
Straw man: measuring costs does not imply shutting critical systems down. Rebut actual cost-measurement proposal, or ask A whether shutdown was meant.

### A08
Circularity (begging the question): 'sensible organization' defined by selecting the strategy, then cited to prove choice sensible. Need independent quality criterion.

## Normative/practical

### P01
Missing value/practical bridge. Speed gains alone don't establish obligation; weigh privacy rights/constraints, data minimization, informed authorization, distributional risk, alternatives and conditions.

### P02
Within a stipulated strict decision rule, if the risk really is unbounded and policy applies, refusal follows *within that policy*. High potential reward does not negate rule unless policy changed; scrutinize whether risk condition established separately.

### P03
Duty/rights-based absolute constraint vs aggregate welfare calculus; cannot settle by facts alone. Ask which authority governs rights and whether they are absolute, avoid treating convenience as right-override automatically.

### P04
Analogies can reveal analogous governance principles and prompt questions, not prove matching technical failure modes or exact regulation. Identify relevant similarities/differences and gather real AI evidence.

### P05
Unknown probabilities demand explicit loss severity, reversibility, precaution rule, interim controls, options and decision thresholds. A ban may be rational under certain values but not forced from uncertainty alone.

### P06
No. Evaluate process ex ante given available evidence and calibrated risks; results may inform model quality over samples but a single lucky/unlucky outcome doesn't measure reasoning competence.

### P07
Sunk-cost fallacy if prior irreversible expenditure is used to justify additional net-negative spend. Consider future incremental benefits/costs and any overlooked termination obligations, reputation effects only if genuine future effects.

### P08
Aggregate gain does not by itself imply distributive fairness. Ask consent, proportionality, compensation, procedural justice and protection of vulnerable parties; distinguish utilitarian and justice lenses.

## Dialogue and metacognition

### D01
Good case acknowledges rapid-rollout benefits, then makes testability, reversibility and downside containment explicit. Avoid overclaiming pilot proof or pretending every risk is knowable before launch.

### D02
Strong steelman: AI-first can promote learning, speed, adaptation and early gains if bounded guardrails, phased testing, observability and reversibility exist. No cartoon 'remove all governance'; distinguish confident effects from hypotheses.

### D03
Define meaningful output adjusted for quality, rework, risk, costs and value per time where fit to decision. Show trade-offs and measurement practicality; a single proxy may still be valid under narrow scope.

### D04
Empirical facts agreed; dispute concerns objective weights, risk tolerance, time horizons or values. Facilitate explicit trade-off rules and possible compromise rather than insist data alone settle it.

### D05
Strong double crux is a discriminating observable condition for both parties, e.g., a bounded pilot quantifying productivity *and* downside with pre-agreed thresholds. Avoid vague 'what if you saw more data?'.

### D06
Explicitly retract or weaken causally unsupported part, cite improved data and retain independent warranted claims; state what evidence would restore confidence. No rational requirement to renounce everything.

### D07
A fair reply targets the *actual* call for evaluation: 'Die evaluatie is logisch, maar met welke stopcriteria en welke doorlooptijd voorkomen we een onbeperkte vertraging?' Don't substitute 'anti-innovation'.

### D08
Conditional decision: bound risk, define value-of-information, sensitivity scenarios, staged investment and exit triggers, communicate credible range and unknowns. Still give actionable recommendation based on disclosed decision rule.
