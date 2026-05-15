# 🧠 ADHD Harmony

**An AI agent spec for ADHD health management Q&A, structured symptom and medication tracking, behavioral observation workflows, consultation preparation, and parent-facing reports.**

ADHD Harmony is an ADHD-specific AI-agent specification and workspace pattern. It helps parents and caregivers ask structured questions about their child's ADHD-related materials, maintain structured symptom, medication, and behavioral diaries, organize diagnostic evaluations and school documents, prepare for appointments and IEP meetings, and draft parent-facing reports for discussion with qualified clinicians and educators.

> **Important safety warning:** ADHD Harmony is not medical software, not a medical device, not diagnosis, not treatment guidance, not emergency triage, not psychological interpretation, not clinical decision support, and not a substitute for professional medical care. Do not use it to make or delay medical decisions. For severe, new, progressive, or concerning symptoms — including self-harm, suicidal ideation, or acute behavioral crises — seek qualified medical care or emergency services immediately. See [DISCLAIMER.md](DISCLAIMER.md) and [TERMS.md](TERMS.md).

## What this project is

ADHD Harmony provides reusable agent instructions, templates, documentation, and example workflows for building a personal ADHD health management assistant around your own files and chosen AI runtime. **It should not be assumed to keep medical data local or private once you use an LLM, hosted agent runtime, cloud workspace, or other external service.**

It is intended for:

- interactive ADHD health Q&A grounded in user-provided notes, evaluations, and source documents;
- structured symptom and medication tracking, including daily check-ins, behavioral observations, medication response logs, side-effect monitoring, and trend summaries;
- organizing ADHD-related history including diagnostic evaluations, psychoeducational testing, neuropsychological reports, and clinical notes;
- maintaining symptom, medication, behavior, sleep, appetite, mood, executive function, and school-performance timelines;
- organizing IEP/504 plan documents, school accommodations, and teacher feedback;
- preparing questions for clinician visits, psychiatrist appointments, and IEP/504 meetings;
- comparing information across appointments, evaluations, and observation logs;
- summarizing user-provided medical and educational records for personal organization and clinician discussion;
- drafting parent-facing reports that can be reviewed with qualified clinicians and educators.

## What this project is not

ADHD Harmony is **not**:

- medical advice;
- diagnosis or prognosis;
- treatment recommendation;
- medication prescription or dosage guidance;
- psychological or neuropsychological interpretation;
- emergency triage or crisis intervention;
- a regulated medical device;
- a replacement for psychiatrists, psychologists, pediatricians, therapists, special education professionals, or emergency services;
- a hosted medical product or patient-facing clinical service without legal, privacy, regulatory, clinical safety, and security review.

## Core features

### Symptom and medication tracking

Symptom and medication tracking is a core ADHD Harmony feature. The agent can maintain a structured private diary that turns short parent check-ins into a longitudinal trend record for clinician discussion.

Useful tracking patterns include:

- daily or scheduled behavioral check-ins covering inattention, hyperactivity, and impulsivity;
- medication dose, timing, effectiveness duration, and side-effect monitoring;
- sleep quality, duration, and bedtime routine adherence;
- appetite and nutrition observations, especially on medication days;
- emotional regulation, mood, anxiety, and irritability tracking;
- executive function observations: task initiation, organization, time management, working memory;
- school performance notes: homework completion, teacher feedback, classroom behavior;
- social interaction observations;
- exercise and physical activity effects;
- flare or crisis flags for acute behavioral episodes;
- trend tables that distinguish raw parent-reported facts from cautious interpretation;
- summary handoffs before follow-up appointments.

The goal is not to diagnose the cause of behaviors, prove medication response, or decide treatment. The goal is to preserve accurate daily facts, show cautious patterns over time, and help parents ask better questions of qualified clinicians.

Full guidance, templates, and synthetic examples are included in [`docs/symptom-medication-tracking.md`](docs/symptom-medication-tracking.md), [`templates/symptom-tracker.md`](templates/symptom-tracker.md), and [`examples/anonymized-symptom-tracking.md`](examples/anonymized-symptom-tracking.md).

### Interactive Q&A

One of ADHD Harmony's core patterns is structured back-and-forth Q&A. Parents can ask the agent questions about their child's evaluation reports, appointment summaries, IEP documents, medication logs, symptom diaries, and draft reports.

Good Q&A use cases include:

- clarifying what a clinician or evaluation report appears to say;
- understanding psychoeducational or neuropsychological testing results;
- identifying contradictions or missing information across records;
- comparing treatment approaches discussed by different clinicians;
- understanding IEP/504 plan accommodations and their rationale;
- converting confusing clinical language into better follow-up questions;
- preparing for appointments through iterative question refinement;
- maintaining continuity across multiple conversations and documents.

Q&A outputs are for personal organization and clinician-discussion preparation only. They are not diagnosis, treatment advice, emergency triage, or clinical decision-making. An ADHD Harmony agent must never tell a parent to start/stop medication, delay care, ignore warning signs, accept/reject a treatment plan, or overrule a clinician.

### Consultation and IEP meeting preparation

ADHD Harmony helps parents prepare for:

- psychiatrist and pediatrician medication reviews;
- psychologist and therapist progress check-ins;
- IEP and 504 plan meetings with school teams;
- neuropsychological evaluation follow-ups;
- multi-disciplinary team meetings.

The agent reviews recent tracking data, journal entries, and uploaded documents to generate prioritized question lists and discussion-point summaries.

### Report generation

ADHD Harmony reports should be structured, source-grounded, and visually clean. The repo includes explicit guidance for modular parent-facing reports with user-specific headings, such as executive summary, child profile, longitudinal timeline, symptom and medication tracking summary, behavioral observations, academic performance audit, clinical report review, discussion points for clinicians, prioritized action plan, and sources.

Use [`REPORTS.md`](REPORTS.md), [`docs/report-generation.md`](docs/report-generation.md), and [`templates/report.html`](templates/report.html) as the baseline.

## Runtime compatibility

ADHD Harmony is designed to be **runtime-agnostic**. It can be adapted to agent systems that support persistent instructions, workspace files, and tool use.

Example target runtimes include:

- Claude Code / Claude-based coding-agent workflows;
- Hermes Agent;
- OpenClaw;
- Manus;
- other local or hosted AI-agent runtimes with equivalent file/tool access.

See [`docs/quickstart.md`](docs/quickstart.md) and [`docs/runtime-compatibility.md`](docs/runtime-compatibility.md) for setup instructions.

## Repository contents

```
.
├── AGENTS.md                    # Core agent instructions
├── IDENTITY.md                  # Agent identity
├── SOUL.md                      # Agent personality and values
├── REPORTS.md                   # Report generation guidelines
├── DISCLAIMER.md                # Medical and legal disclaimer
├── PRIVACY.md                   # Privacy model
├── SECURITY.md                  # Security policy
├── TERMS.md                     # Terms of use
├── LICENSE                      # MIT license
├── docs/
│   ├── quickstart.md            # Getting started guide
│   ├── usage.md                 # Workflow documentation
│   ├── symptom-medication-tracking.md
│   ├── report-generation.md
│   ├── runtime-compatibility.md
│   ├── privacy-model.md
│   ├── red-flags.md             # ADHD-specific red flags and escalation
│   └── school-documents.md      # IEP/504 plan guidance
├── templates/
│   ├── USER.md                  # Child profile template
│   ├── ADHD_Journal.md          # Daily journal/timeline template
│   ├── symptom-tracker.md       # Structured symptom tracker
│   ├── medication-log.md        # Medication monitoring template
│   ├── qa-log.md                # Q&A memory template
│   ├── handoff.md               # Cross-session continuity
│   ├── school-feedback.md       # Teacher/school observation template
│   └── report.html              # HTML report template
├── examples/
│   ├── anonymized-symptom-tracking.md
│   ├── anonymized-medication-log.md
│   ├── anonymized-qa.md
│   ├── anonymized-report.html
│   └── anonymized-journal.md
└── tests/
    └── test_templates.py
```

## Privacy, LLM submission, and local data model

The public repository contains only generic instructions, templates, and synthetic examples. It does not contain real medical records, educational documents, or personal identifiers.

However, actual use of ADHD Harmony will often involve submitting sensitive medical and educational information to whatever AI/runtime provider the user chooses. A local workspace protects you from accidentally publishing private files in this repository. It does not by itself guarantee privacy from your chosen model provider or runtime.

**Do not commit:**

- medical records or evaluation reports;
- IEP or 504 plan documents;
- school report cards or teacher feedback;
- therapy or counseling notes;
- medication prescriptions or pharmacy records;
- symptom/medication diaries or check-in logs containing real data;
- personal identifiers;
- API keys or tokens;
- exported reports containing real patient data.

## License

ADHD Harmony is released under the MIT License.

This project is adapted from the [Spine Harmony](https://github.com/d2ma-tech/spine-harmony-agent) agent specification pattern by D2MA Limited. Please preserve attribution when reusing or adapting this project.
