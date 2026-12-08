# RouteRise 2.0 — 10-Slide Speaker Script, Live Demo Checklist & Viva Q&A
**Student:** Aaroh Wankhade | **Roll No / ID:** 150096726175 | **Batch:** B.Tech CSE 2025–2029 (Semester II)  
**Institution:** ITM Skills University — School of Future Tech

---

## Part 1: 10-Slide Speaker Script
- **Slide 1 (Introduction):** "Good morning. My project is Case Study #125, Variant E: RouteRise Logistics in Ahmedabad. I designed a Zero-Trust AI workflow that turns 33,600 synthetic shipment records into verified exception reports and customer updates."
- **Slide 2 (Problem):** "RouteRise handles 1,200 shipments every day. Staff manually read raw tracking notes, which delays reports and causes counting mistakes or unsafe delivery promises."
- **Slide 3 (Case Parameters & Objectives):** "Our variant specifies Ahmedabad, 1,200/day, 4 weeks of synthetic data, comparing two free-tier AI tools, a 10-run weekly reliability test, and answering whether week-on-week summaries stay consistent."
- **Slide 4 (Zero-Trust Arithmetic Solution):** "My key engineering decision is separating language understanding from math: AI classifies notes and drafts text, Python & Excel independently verify every count and late flag, and the Operations Manager approves customer messages."
- **Slide 5 (Architecture & Tech Stack):** "Data enters as synthetic CSV, passes Python schema and PII redaction, goes to Gemini 2.5 Flash (or our clearly labelled Offline Fallback when no `AIza...` key is active), gets verified by Python/Excel, and reaches our React Command Center."
- **Slide 6 (4-Stage Workflow):** "Here are the four stages: Synthetic Data & PII Gate → AI Summarisation → Verification Decision Gate (`MATCH`/`MISMATCH`) → Human-in-the-Loop Approval and Final Report/Mail."
- **Slide 7 (Live Demo):** "This is our live Command Center at `http://127.0.0.1:8765`. Let me walk you through a live shipment from ingestion to verification and Mail dispatch."
- **Slide 8 (Prompt Engineering):** "We split the work into three 6-block prompts—P1 (Classifier), P2 (Summary), and P3 (Customer Drafter)—with negative constraints, `[PLACEHOLDERS]`, and strict JSON contracts."
- **Slide 9 (Testing & Validation):** "Across 33,600 records we found 0 duplicates and 0 SLA mismatches. On our 35-case audit in Offline Fallback mode we scored 34 Correct and 1 Partly correct. Live 10-run execution is honestly marked `NOT_EXECUTED` until a valid `AIza...` key is configured."
- **Slide 10 (Responsible AI, Syllabus & Conclusion):** "We enforce synthetic data, PII redaction, no unverified ETAs, and Human-in-the-Loop approval. Weeks 1–3 stay consistent (9.67%–10.01%) while Week 4 surfaces a real 11.96% weather spike. Decision: GO with verification and HITL."

---

## Part 2: Live Demo Checklist (`http://127.0.0.1:8765`)
1. **01 Overview:** Click **SG Highway** on the Ahmedabad map to show live CSV hub telemetry.
2. **02 Data Explorer:** Click **`+ Generate 5,000 Mock Shipments`** to show live schema/duplicate/SLA validation.
3. **03 AI Pipeline:** Run **Monsoon + Traffic**, then toggle **`Inject Arithmetic Drift (+2)`** to show Gate 3 blocking `MISMATCH`, toggle **`Inject Unverified ETA`** to show Gate 4 blocking false promises, and click **`PII Leak Test`** to show Gate 1 redacting name/phone/address.
4. **05 Prompt & 10-Run Lab:** Show P1/P2/P3 6-block prompts, 35-case audit table, and honest 10-run status.
5. **06 Reports & HITL:** Click **`Download Report PDF`** (what caused what, why, and exact frequencies), then click **`Send via My Mail App ✉`** to open Apple Mail with `From: aarohwankh@gmail.com`.

---

## Part 3: Top 5 Viva Questions & Answers
1. **Why use both Gemini and Python?** Gemini understands messy human text; Python/Excel deterministically verifies every count, percentage, and `actual > sla` flag so AI math errors never reach management.
2. **What happens if AI counts don't match Python?** Gate 3 flags `MISMATCH` and blocks the report and customer Mail dispatch.
3. **Do week-on-week summaries stay consistent?** Yes—for identical inputs, deterministic verification guarantees consistent totals, while faithfully surfacing real operational changes (Weeks 1–3: `9.67%–10.01%`; Week 4: `11.96%`).
4. **Why Human-in-the-Loop instead of auto-sending emails?** Customer delay messages carry SLA and reputational risk; an Operations Manager must approve before dispatch.
5. **How do you protect API keys and PII?** API keys live only in gitignored `.env` (never in frontend JS or Git), and Gate 1 redacts phones, emails, names, and flat addresses before external AI calls.
