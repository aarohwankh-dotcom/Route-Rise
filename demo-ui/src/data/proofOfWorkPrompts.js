export const PROMPT_ITERATIONS = [
  {
    version: 'v1.0',
    label: 'Unconstrained Free-Text Baseline',
    variableChanged: 'Initial single-shot prompt (no schema or negative constraints)',
    observedImpact: 'Count drift (+/- 2 to 5), inconsistent formatting, invented "by 5 PM" ETA promise, and rain+traffic misclassification.'
  },
  {
    version: 'v1.1',
    label: 'Strict JSON + Negative Constraints',
    variableChanged: 'Isolated format & constraints (added 6-block structure, JSON schema, no-ETA & zero-PII rules)',
    observedImpact: 'Eliminated prose formatting errors and banned ETA promises, but LLM still drifted on daily totals.'
  },
  {
    version: 'v1.2',
    label: 'Zero-Trust Arithmetic + Weather Precedence',
    variableChanged: 'Offloaded all counting to Python/Excel ([VERIFIED_JSON_STATS]) + added Weather=>Traffic precedence rule',
    observedImpact: '0% arithmetic/SLA mismatch across 33,600 rows; 34/35 Correct + 1/35 Partly correct in 35-case audit.'
  }
];

export const PROOF_OF_WORK_PROMPTS = [
  {
    id: 1,
    shortLabel: 'Prompt 1 · Workflow',
    title: 'Prompt 1 — Problem Canvas & 4-Stage Workflow Design',
    syllabus: 'Unit 4 (CO4: Problem Identification, Workflow Mapping, Input -> AI -> Validation -> Output)',
    prompt: `ROLE: You are a senior AI Solutions Architect specializing in logistics operations and workflow design.

CONTEXT: I am a junior AI solutions engineer working on Case Study #125 (Variant E) for RouteRise, a courier company in Ahmedabad processing 1,200 shipments/day (33,600 synthetic records over 4 weeks across 8 zones: SG Highway, Navrangpura, Maninagar, Bopal, Naroda GIDC, Satellite, Vastrapur, Prahladnagar). Operations staff currently read unstructured tracking notes manually to write daily exception reports and customer updates, causing late reports, counting mismatches (e.g., reporting 116 instead of 114), and risky ETA promises.

TASK:
1. Create a complete 6-element Problem Canvas (User, Input, Output, Pain Point, Success Measure, Risk).
2. Design a 4-stage workflow ("Zero-Trust Arithmetic Architecture") using standard flowchart symbols: Start/End (ovals), Process (rectangles), Decision Gate (diamond), and Human-Review (hexagon) in Mermaid syntax.
3. Provide a clear justification for every stage and every human checkpoint.

CONSTRAINTS:
- NEGATIVE CONSTRAINT 1: Never allow an LLM to be the sole source of truth for arithmetic counts, percentages, or SLA flags.
- NEGATIVE CONSTRAINT 2: Never use real customer names, phone numbers, or street addresses—use synthetic zero-PII data only.

EXAMPLE:
If AI reports 116 exceptions and Python/Excel recomputes 114, the Decision Gate must flag "MISMATCH" and block the report from reaching the Operations Manager.

FORMAT:
Return:
1. A Markdown table for the Problem Canvas.
2. A Mermaid flowchart diagram block.
3. Bullet-point justifications for Stages 1-4 and the Human-in-the-Loop checkpoint.`
  },
  {
    id: 2,
    shortLabel: 'Prompt 2 · Tool Selection',
    title: 'Prompt 2 — Free-Tier AI Tool Selection & Comparison',
    syllabus: 'Unit 1 (CO1: Generative AI, LLMs, Capabilities & Limitations, Tool Selection)',
    prompt: `ROLE: You are an AI Systems Evaluator advising a logistics startup on zero-cost, free-tier LLM adoption.

CONTEXT: RouteRise Ahmedabad needs to classify ~120 daily shipment exception notes (out of 1,200 shipments/day) and generate daily/weekly summaries within strict budget ($0 free tier) and privacy constraints.

TASK: Compare two free-tier AI tools—Google Gemini Free Tier (Gemini 2.5 Flash) vs. ChatGPT Free Tier (GPT-4o capped / GPT-4o mini fallback)—on the exact same shipment triage task across six criteria: Free-Tier Usage Limits, Accuracy, Context Window, Speed & Cost, Privacy, and Integration. Conclude with a justified final recommendation.

CONSTRAINTS:
- NEGATIVE CONSTRAINT 1: Do not invent benchmark timings or accuracy percentages unless explicitly marked as estimated or tested on a specific sample.
- NEGATIVE CONSTRAINT 2: Explicitly note free-tier rate limits (RPM, TPM, RPD, or message caps) and context-window bottlenecks.

EXAMPLE:
Explain why a 1M-token context window (Gemini 2.5 Flash) avoids chunking a full daily shipment batch compared to smaller free web chat limits.

FORMAT:
Provide a structured Markdown comparison table followed by a 3-sentence "Final Selection & Justification" block.`
  },
  {
    id: 3,
    shortLabel: 'Prompt 3 · P1/P2/P3 Chain',
    title: 'Prompt 3 — Building the 6-Block Prompt Library (P1, P2, P3) + Chaining Contracts',
    syllabus: 'Unit 2 (CO2: Role, Context, Task, Constraints, Examples, Format, Task Decomposition & Prompt Chaining)',
    prompt: `ROLE: You are an expert Prompt Engineer designing modular, production-safe prompt chains.

CONTEXT: To avoid overloading a single prompt with reading 1,200 rows, counting totals, summarizing trends, and writing customer SMS updates, we are decomposing RouteRise into a 3-prompt chain: P1 (Exception Classifier), P2 (Daily/Weekly Summary Generator), and P3 (Customer Update Drafter).

TASK: Write all three reusable prompt templates (P1, P2, P3). Each prompt MUST explicitly include all six building blocks (Role, Context, Task, Constraints, Examples, Format), reusable [PLACEHOLDERS], strict JSON output schemas, and explicit interface contracts showing how P1's output feeds Python/Excel verification before P2 and P3 run.

CONSTRAINTS:
- NEGATIVE CONSTRAINT 1 (P1): Do NOT invent new cause categories outside ["Traffic/Route Congestion", "Address/Contact Issue", "Weather/Waterlogging", "Hub Sorting Delay", "Vehicle Breakdown", "Customer Unavailable", "None"].
- NEGATIVE CONSTRAINT 2 (P2): Never alter, round differently, or recalculate any number inside [VERIFIED_JSON_STATS].
- NEGATIVE CONSTRAINT 3 (P3): NEVER promise a specific delivery time or ETA (e.g., "by 5 PM", "tomorrow", "within 2 hours") and NEVER include PII.

EXAMPLE:
P1 Input: "SHP-AMD-20261102-0014 | SLA:24 | Actual:31 | Heavy downpour in Bopal slowed dispatch."
P1 Output: {"shipment_id":"SHP-AMD-20261102-0014","cause":"Weather/Waterlogging","confidence":0.95}

FORMAT:
Present P1, P2, and P3 in separate labelled code blocks with their JSON interface contracts and sample input/output pairs.`
  },
  {
    id: 4,
    shortLabel: 'Prompt 4 · Iteration',
    title: 'Prompt 4 — Single-Variable Prompt Iteration (v1.0 -> v1.1 -> v1.2)',
    syllabus: 'Unit 2 (CO2: Prompt Testing, Comparison, Debugging & Output Optimization)',
    prompt: `ROLE: You are an AI Quality & Prompt Debugging Engineer.

CONTEXT: Our initial unconstrained prompt (v1.0) asked the LLM to read tracking notes, count exceptions, write a summary, and draft customer messages in free text. Across test runs, v1.0 suffered from count drift (+/- 2 to 5), inconsistent formatting, an invented "by 5 PM" delivery promise, and misclassification of notes mentioning both rain and traffic.

TASK: Design and document two disciplined improvement iterations (v1.0 -> v1.1 and v1.1 -> v1.2), changing ONLY ONE variable per iteration. Explain the exact failure observed, the single change made, and the resulting improvement.

CONSTRAINTS:
- NEGATIVE CONSTRAINT: Do not change multiple prompt dimensions in a single iteration; isolate format/constraints in v1.1 and arithmetic ownership + cause-precedence in v1.2.

EXAMPLE:
v1.1 -> v1.2 change: Offload all counting to Python/Excel and inject [VERIFIED_JSON_STATS] into P2, plus add the precedence rule "Weather causing traffic => Weather/Waterlogging" in P1.

FORMAT:
Return a 3-row Version History table (Version | Single Variable Changed | Observed Impact) plus a short debugging reflection.`
  },
  {
    id: 5,
    shortLabel: 'Prompt 5 · Python Gate',
    title: 'Prompt 5 — Synthetic Dataset & Python Deterministic Verification Engine',
    syllabus: 'Unit 3 (CO3: AI-Assisted Coding, Debugging, Documentation & Testing) + Unit 4 (CO4: Automation)',
    prompt: `ROLE: You are a senior Python Backend Engineer building a deterministic verification and privacy layer.

CONTEXT: RouteRise needs 4 weeks of synthetic shipment data (28 days x 1,200 shipments/day = 33,600 records) across 8 Ahmedabad hubs, a formula-driven Excel workbook, and a Python pipeline that performs:
(a) Schema, missing-value, duplicate-ID, date, SLA (>0), and zone validation.
(b) Regex-based PII detection & redaction (phones, emails, customer names, flat/street addresses).
(c) Live Gemini 2.5 Flash API integration via os.environ["GEMINI_API_KEY"] with a clearly labelled OFFLINE_FALLBACK mode.
(d) Independent recomputation of late flags (actual_hours > sla_hours), daily/weekly counts, MATCH/MISMATCH gating, and a persistent audit_trail.jsonl log.

TASK: Write clean, modular Python code for generate_data.py (creating the 33,600-row CSV, 35-case test CSV, and formula-driven Excel workbook via openpyxl) and routerise_pipeline.py.

CONSTRAINTS:
- NEGATIVE CONSTRAINT 1: Never hardcode API keys in code or expose them to the frontend—always read GEMINI_API_KEY from environment variables / gitignored .env.
- NEGATIVE CONSTRAINT 2: Never represent offline rule-based fallback outputs as live LLM responses.

EXAMPLE:
Excel Daily_Recompute_7Days must include =IF(C5=M5,"MATCH","MISMATCH") to catch an intentional +2 LLM count drift on Day 4.

FORMAT:
Provide well-documented Python functions with clear docstrings and CLI verification output.`
  },
  {
    id: 6,
    shortLabel: 'Prompt 6 · Audit & 10-Run',
    title: 'Prompt 6 — 35-Case Scored Audit & 10-Run Weekly Reliability Protocol',
    syllabus: 'Unit 5 (CO5: Evaluating AI Outputs — Hallucinations, Accuracy, Reliability & Fact-Checking)',
    prompt: `ROLE: You are an AI Validation & Reliability Auditor.

CONTEXT: Case Study #125 requires:
(1) Scoring at least 30 test cases (we use 35 cases in test_cases_35.csv) as Correct, Partly correct, Wrong, or Unverifiable.
(2) Running the weekly summary prompt 10 independent times to measure reliability and answer the business question: "Do week-on-week summaries stay consistent?"

TASK:
1. Write explicit, evidence-based scoring rules in Python (no hardcoded case numbers) to evaluate the 35 test cases against ground truth and ETA policy gates.
2. Write a 10-run reliability test function that calls Gemini 2.5 Flash 10 times, validates JSON, compares counts to Python's verified totals, and logs latency/errors—or honestly reports NOT_EXECUTED if no active AIza... key is configured.
3. Explain how to answer the business question using our 4-week rates (Week 1: 9.67%, Week 2: 9.90%, Week 3: 10.01%, Week 4: 11.96%).

CONSTRAINTS:
- NEGATIVE CONSTRAINT: Never fabricate 10-run LLM outputs or fake 100% reliability scores when the live API was not executed.

EXAMPLE:
Clarify that "week-on-week consistency" means repeated runs on the same input produce identical verified counts, while real operational spikes (like Week 4's 11.96% weather spike) are faithfully surfaced rather than smoothed over.

FORMAT:
Provide the Python scoring logic, a 4-week consistency summary table, and a Hallucination & Error Log table.`
  },
  {
    id: 7,
    shortLabel: 'Prompt 7 · Ethics & HITL',
    title: 'Prompt 7 — Responsible AI Review, Productivity & Final Report',
    syllabus: 'Unit 5 (CO5: Responsible AI — Bias, Privacy, Copyright, Ethics, Human Oversight & Reflection) + Unit 3 (CO3: Reports)',
    prompt: `ROLE: You are an AI Ethics & Governance Reviewer preparing the final Case Study #125 executive report.

CONTEXT: RouteRise 2.0 handles customer shipment delays and drafts external SMS/email updates. We must evaluate Bias & Fairness, Privacy, Copyright & Transparency, and choose between Human-in-the-Loop (HITL), Human-on-the-Loop, or Human-out-of-the-Loop.

TASK:
1. Write a Responsible AI review ending with a justified GO / NO-GO recommendation.
2. Create a Before vs. After productivity table, clearly separating independently measured dataset metrics (33,600 rows, 0% SLA mismatch) from estimated time savings (~105 min -> ~12 min/day).
3. Write a concise reflection (what worked, what failed, what to change next) and a complete AI-Use Disclosure.

CONSTRAINTS:
- NEGATIVE CONSTRAINT: Do not recommend Human-out-of-the-Loop (fully automated customer messaging) due to SLA and reputational risk.

EXAMPLE:
Require the Operations Manager to review verified totals and click "Send via My Mail App" (aarohwankh@gmail.com) before any customer update is dispatched.

FORMAT:
Structure this as a clean executive report ready for PDF export with ITM Skills University & School of Future Tech headers.`
  },
  {
    id: 8,
    shortLabel: 'Prompt 8 · UI & Viva',
    title: 'Prompt 8 — Interactive Command Center UI & Viva Demonstration Script',
    syllabus: 'Unit 3 (CO3: Presentations & Documentation) + Unit 5 (CO5: AI Solution Demonstration)',
    prompt: `ROLE: You are a senior React/Vite UI Designer and Academic Viva Coach.

CONTEXT: I have a Python backend (server.py) serving 33,600 verified shipment records, live CSV upload, PII redaction, 4-stage fault injection (+2 drift, ETA hallucination, PII leak, weather ambiguity), PDF cause/frequency report generation, and macOS Mail App dispatch.

TASK:
1. Design a 6-section React + Framer Motion Command Center (01 Overview with interactive Ahmedabad hub map, 02 Data Explorer with 5,000-row mock generator, 03 AI Pipeline with fault injection, 04 Verification Audit Trail, 05 Prompt & 10-Run Lab, 06 Reports & HITL Mail dispatch).
2. Write a 10-slide presentation outline (telling the story from Problem -> Zero-Trust Solution -> Architecture -> Prompts -> Live Demo -> Results -> Responsible AI) plus a 5-minute live viva script and top 5 viva Q&As.

CONSTRAINTS:
- NEGATIVE CONSTRAINT: Every number displayed in the UI must come from backend calculations—no decorative fake progress bars or hardcoded batch counts.

EXAMPLE:
In 03 AI Pipeline, toggling "Inject Arithmetic Drift (+2)" must dynamically compare against the selected date's actual CSV count and trigger MISMATCH at Gate 3.

FORMAT:
Provide the UI component architecture, the 10-slide deck structure, and the step-by-step live demo checklist.`
  }
];
