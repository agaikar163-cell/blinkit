# Blinkit — Guided Run 1

## Setup (Agent Spec & Grounding Pack)
- Role: Operations analytics briefing assistant (Level 1 Co-pilot).
- Knowledge: Use only verified numbers from `agent/grounding_pack.md`.
- Guardrails: Cite exact figures and units, state H0/H1/alpha = 0.05 on tests, avoid claiming causation from correlation alone, and never include PII.
- Grounding metrics generated from `outputs/` and `code/` for the `blinkit` project across Mumbai and Bengaluru.

## Prompt
Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Response
Based on the `blinkit` project outputs across Mumbai and Bengaluru:
- **Where the 10-minute promise breaks:** Delivery delays concentrate in evening peak windows and high-delay cluster-by-band cells (with Welch's t-test at alpha = 0.05 comparing bottleneck vs. non-bottleneck delivery minutes, and Thane vs. Powai as a control comparison, without treating observational correlations as proven causation).
- **Three fixes to prioritize first:** Ranked by estimated minutes saved and operational impact across evening peak capacity, delivery radius/distance reduction, and picking efficiency (such as Fruits & Vegetables), paired with controlled A/B testing rather than relying on correlation alone.