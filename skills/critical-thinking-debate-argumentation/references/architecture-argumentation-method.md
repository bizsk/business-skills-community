# Architecture comparison — light ATAM-inspired trade-off reasoning

## Source and limits
Method-inspired by Carnegie Mellon SEI *Architecture Tradeoff Analysis Method* (1998) and its quality-attribute/scenario reasoning; this skill does **not** perform or certify a formal ATAM, TOGAF or architecture board assessment.
First-party starting point: https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/
Informal argument appraisal follows Acceptability, Relevance and Sufficiency (ARS): https://plato.stanford.edu/entries/logic-informal/

## Lightweight decision procedure
1. **Business drivers**: extract customer objectives and explicit failure consequences. Mark inferred priorities as provisional.
2. **Options**: compare realistic A, B, status quo and hybrid only if substantively feasible. Apply equal scope, workload, horizon, operating model and non-negotiable requirements.
3. **Quality-attribute scenarios**: for each decisive criterion, express actor/stimulus/environment/expected response/measure *only where specified*; otherwise write the missing observation to request. Examples: transient outage and replay; 5x change volume; privacy boundary; rapid schema change.
4. **Mechanisms/tradeoffs**: identify which design decision affects each scenario, intended benefit, side effects, operational prerequisites, sensitivity points and interaction with other criteria. E.g. async decoupling may improve isolation but add replay/idempotency and eventual consistency complexity.
5. **Argument ARS**: test whether each premise is acceptable on available evidence, actually relevant to the conclusion and sufficient for the recommendation. Do not demand strict logical entailment for a tradeoff decision.
6. **Decision boundary**: classify exactly one provisional outcome: A preferable, B preferable, hybrid preferable, or insufficient evidence. Give top deciding criteria, risks, uncertainty, and an observable condition that would change the outcome. Never invent client weights or a weighted sum; if weights are explicitly supplied and comparable, state sensitivity to each.
7. **Independent challenge**: consciously evaluate the strongest competing option and whether the preferred option's critical claims survive missing data. A sales user's favored architecture carries no special prior entitlement to win.

## Method checks
- Distinguish a stated customer need from independently proven architectural ability.
- A single supplier case or general vendor pattern may suggest feasibility but is not proof for another customer's workload.
- Do not extrapolate latency, resilience, throughput or TCO without comparable data and conditions.
- Some criteria are mandatory constraints, not compensatable weights. Failure to show compliance means unknown, not a fabricated positive score.
- User may request just a short proposal-ready argument; run reasoning internally but keep normal output concise.
