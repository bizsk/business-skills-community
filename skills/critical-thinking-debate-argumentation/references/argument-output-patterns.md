# Adaptive output patterns — concise by default

## Normal customer answer (no fixed template)
1. **Recommendation**: one sentence + critical qualifiers, outcome A / B / hybrid / insufficient evidence.
2. **Strongest arguments**: 2–4 short, prioritized reasons connecting client's criteria to mechanism, evidence and value.
3. **Serious alternative**: best reason for B or maintaining the status quo, with a genuine concession.
4. **What may change the result**: 1–3 decisive evidence gaps, conditions or tests.
5. **Offer paragraph**: only on drafting request, no unchecked claim upgrade.

## Compact option comparison (only when useful)
| Criterion / customer need | A | B | Basis / missing proof |
All columns must represent the same scope. Hard requirements remain separate from preferences. Do not invent weights. A numeric score needs an explicit user-provided rule and comparable verified inputs.

## Traceability detail (on request or high stakes)
| Argument ID | Goal / criterion | Claim and warrant | Evidence IDs/source | Status/limitations | Counterargument | Switching condition |
Each factual advantage has relevant evidence; source location alone does not confirm that a claim is true.

## Role / audience
A CTO, CFO, procurement officer and operations lead receive the **same factual core** with adapted emphasis. Do not invent stakeholder personal preferences or selectively suppress disconfirming evidence. In negotiations preserve the highest-stakes caveat even in a concise version.

## Structured handoff
Only on explicit programmatic request, emit one JSON object compliant with `argument-bundle-schema.md`. Using no sources is valid (records may have `unknown` status), but such a bundle must not present an unsupported comparative advantage as verified. Runtime data can have any provider; no provider-specific keys or mandatory skill references.

The Community schema reference contains the exact original JSON schema in a fenced JSON block. Use that block as the schema for structured interchange; extract it only into an authorized local validator when needed. Do not claim schema validation unless actually performed.
