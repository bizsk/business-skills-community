# Adaptive Intake & Performance — measurement contract v1.3

## Silent preflight decision (D01, D08)
Assess mode, factual stakes, whether decisive assertions are source-dependent, evidence availability, contradiction signals, required deliverable and tool availability. Use LIGHT / STANDARD / DEEP routes described in SKILL.md. Escalate on material contradiction, dubious data, high-stakes causal outcomes or unsupported numerical promise. Never skip necessary checks to reduce tokens.

## Minimal loading map
- Pure formal analysis: SKILL + logic-and-argumentation; fallacies reference only on specific fallacy classification.
- Training: training-mode + exercises; answer keys only **after** learner attempt. Never load evidence protocol for purely fictional tasks.
- Debate / Socratic: debate-and-philosophy; source-integrity only when external claims carry the dispute.
- Commercial A vs B: commercial-argumentation + runtime-evidence-contract; load source-integrity only for contested/source-dependent consequences; architecture method only for architecture choices.
- Output patterns, schema and theory only on explicit detailed/structured request.
- This intake reference is for routing performance evaluation, **not mandatory each turn**.

## Optimization rules
Prefer one pass through necessary references and one targeted source search batch. Reuse provided verified locators only within their proven scope; do not infer independent verification across conversations. Do not load irrelevant specialist skills. Do not generate full ID ledgers for low-stakes conversation. Minimize quotes, duplicate descriptions, boilerplate, repeated prompts and large training keys. Preserve all decisive qualifications.
Performance stops when sufficient relevant evidence supports a calibrated decision, *not* after a fixed number of sources or because a token cap was reached. When sources/tools are unavailable, say so and give useful conditional reasoning.

## Instrumentation
Measure for fixed prompt and controlled environment:
- **input tokens** (system+loaded skill+references+conversation+tools when measurable), **output tokens**, total tokens
- number/byte size of loaded references and source snippets
- tool calls, redundant lookups, elapsed time (p50/p95), retry rate
- factual errors, evidence classification accuracy, counterargument adequacy, answer usefulness, overcautious deferrals, false escalations, missed escalations.
Record missing telemetry as N/A. A shorter answer alone is not verified token efficiency.

## Benchmark gates
Baseline v1.2.0 and candidate v1.3.0 on same frozen model/config and tools, blind order where possible. Test 60 unseen adversarial cases plus existing regressions; include LIGHT, STANDARD, DEEP, TRAIN and debate multistep. Target reductions in median token usage and p95 latency **only conditional on no critical evidence failures or quality degradation**; set numeric thresholds after measuring baseline and explicitly approve them. Never invent usage, metrics, independent human review or T3 success.
