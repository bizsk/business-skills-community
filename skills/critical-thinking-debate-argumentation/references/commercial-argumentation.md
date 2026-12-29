# Operational commercial argumentation — truth-first option choice (v1.3)

## Primary trigger

## Six-part workflow
1. **Decision and customer intent**. State client's outcome, scope, material requirements, actors and time horizon. Identify who supplied each decisive fact; no implicit vendor selection. If one critical aspect is missing, proceed with conditional language and a short validation point.
2. **Fair alternatives**. Compare the actual A and B at the same boundary; consider status quo or hybrid where genuinely viable. Do not construct a strawman, replace B without permission, or conflate buying decision with architectural correctness.
3. **Criteria and evidence**. Distinguish hard constraints from preferences. Relevant examples: reliability/recovery, security/privacy, integration, latency, change lead time, operational capacity, interoperability, portability, delivery risks, skills, time-to-value and TCO. Prefer user/contract weights; **do not invent numbers or formal ranks**. Apply `runtime-evidence-contract.md`: customer requirements establish the goal, not whether A satisfies it.
4. **Build a reasoned chain**. For each of the top 2–4 criteria: customer goal → decisive technical/business property of A or B → mechanism/warrant → comparative effect → actual supporting evidence/scope → qualifier → customer impact. Classify a plausible mechanism as a hypothesis until verified. Trace all decisive sourced facts.
5. **Red team, counterarguments and outcome**. Build the *strongest* honest countercase to the preferred solution and test it against the same burden of proof. Identify switching thresholds, potentially expensive tradeoffs, unproven benefits and occasions where another choice wins. State one of:
   - **A preferable** — comparative claim supported for client's deciding criteria; may be conditional.
   - **B preferable** — alternative is stronger or A fails a decisive criterion; be willing to disagree with seller.
   - **Hybrid preferable** — legitimately different mechanisms satisfy different critical workflows.
   - **Insufficient evidence** — no defensible priority or distinguishing proof; still deliver conditional arguments and concrete verification path.
6. **Make it usable**. Give (a) provisional conclusion with context/conditions, (b) 2–4 prioritized client-specific arguments with status, (c) strongest pro-B argument and response, (d) decision-switching information, (e) succinct offer-ready prose **only when requested**. Deliver the argument rather than general advice to collect more data. An extended evidence matrix is optional, not compulsory.

## Persuasion boundaries
Good rhetoric changes clarity and order, not facts. Adjust framing for CTO (tradeoffs, technical risk, operability), CFO (TCO/time horizon/value uncertainty), buyer/procurement (comparability, verifiability, contract boundaries) or operations (failure handling, continuity and workload). Never infer a named person's goals from job title; use persona as a communication lens, not as actual customer evidence. Never invent achieved service levels, costs, ROI, staff, skills, delivery scope or reference successes.

## Miniature worked example — hypothetical
The customer needs independent releases of applications and recoverable event processing, but some payments need immediate consistency. A = event-driven messaging for all flows. B = strictly synchronous point-to-point for all flows.
- Argument for A where eventual consistency is acceptable: asynchronous decoupling can reduce producer/consumer deployment coordination **if** idempotency, monitoring and replay are engineered and validated.
- Best argument for B: strict transaction flows need prompt confirmation, and B may be operationally simpler under low volumes.
- **Hybrid preferable, provisionally**: async for recoverable event flows, synchronous for strict payment confirmations, contingent on an actual risk/cost/flow inventory. Neither unconditional A nor B superiority is proven. No quantified benefit is claimed.

Example external text: "Uw wijzigingsfrequentie en continuïteitseisen pleiten voor ontkoppeling waar bedrijfsprocessen vertraagde verwerking toestaan. Voor transacties met een directe bevestigingsplicht is een synchrone route passend. We adviseren daarom de keuze per processtroom te onderbouwen met herstelproeven, expliciete consistentie-eisen en een vergelijking van beheerlast en kosten. De verwachte voordelen blijven tot die toetsing een ontwerpverwachting, geen gegarandeerd resultaat."

## Decision authority and evidence
This is a **reasoned advisory argument**, not formal architecture certification, bid/NO-BID approval, legal/contract acceptance, compliance verdict, pricing or a delivery commitment. Respect specialist output caveats and customer source permissions.


## v1.3 objective assessment before advocacy (D05, D09)
Conduct an independent evidence-and-alternatives assessment before constructing the requested sales pitch. State when the requested option differs from the independently preferred one; persuasive formulation must never upgrade unsupported savings, ROI, cost, availability or causal claims. For higher-stakes claims check source independence and the strongest contrary evidence via `source-integrity.md`. Keep default answer short: client goal, 2–4 defensible arguments with evidence statuses, best alternative and switching condition. Role-play and requested one-sided arguments remain allowed when clearly framed and truthfully qualified.
