# Report Guidelines

Reports should be parent-facing, source-grounded, visually clean, and suitable for review with qualified clinicians and educators.

ADHD Harmony reports are not fixed medical forms. Each child will have different history, evaluations, medications, school accommodations, and questions. The report generator should therefore use a **modular structure**: start from a consistent ADHD health report skeleton, then rename, omit, add, or merge sections based on the child's actual source material.

## Required caveats

Every report should:

- state what sources were reviewed;
- flag transcription, OCR, or model uncertainty;
- separate source facts from interpretation;
- avoid diagnostic certainty;
- state that AI-generated observations are not clinical interpretation, diagnosis, or treatment planning;
- recommend clinician verification;
- include red-flag / urgent-care caveats where appropriate.

## Recommended report structure

Use child-specific headings, but prefer a structure similar to this when enough source material exists:

1. **Executive Summary** — concise answer: what the report is about, why it matters, and what decisions/questions it supports.
2. **Child Profile** — age range, diagnosis date, ADHD subtype, and relevant context only; avoid unnecessary identifiers in shareable versions.
3. **Longitudinal Timeline** — timeline length should match the child, e.g. "6-Month Timeline", "2-Year Timeline", or "Since Diagnosis Timeline".
4. **Symptom & Medication Tracking Summary** — parent-reported behavioral observations, medication response logs, side-effect tracking, sleep and appetite data, mood and emotional regulation notes, executive function observations, and school performance context. Keep raw facts separate from cautious interpretation.
5. **Behavioral Observation Summary** — home behavior patterns, school behavior reports, social interactions, and setting-specific observations. Note the source of each observation.
6. **Academic & School Performance** — homework completion, classroom behavior, teacher feedback, test performance, and IEP/504 progress.
7. **Evaluation & Testing Summary** — summarize diagnostic evaluations, psychoeducational testing, and neuropsychological reports. Quote official findings separately from agent interpretation.
8. **Clinical Report Audit** — inconsistencies, missing details, unclear wording, or items to verify across documents.
9. **Treatment Overview** — current medication regimen, behavioral therapy status, school accommodations, and other interventions. Source-grounded and non-prescriptive only.
10. **Comorbidity Screening Notes** — observations relevant to common ADHD comorbidities (anxiety, depression, ODD, learning disabilities, sleep disorders) for clinician discussion.
11. **Discussion Points for Your Clinician** — prioritized questions for the psychiatrist, pediatrician, psychologist, or therapist.
12. **Discussion Points for School Team** — prioritized questions for IEP/504 meetings or teacher conferences.
13. **Prioritized Action Plan** — framed as "items to discuss/verify", not instructions to self-treat or self-manage.
14. **Sources** — files, reports, evaluations, school documents, conversations, and caveats.

## Section adaptation rules

- Rename sections to match the child's actual condition and materials.
- Do not include empty sections just to match the template.
- Keep official clinician/psychologist statements separate from agent interpretation.
- If symptom/medication tracking is used, include a compact trend table and state the tracking period, frequency, missing entries, and whether the pattern is stable, mixed, improving, or worsening without claiming diagnosis or treatment success.
- If multiple evaluations exist, compare findings across evaluations while noting different evaluators, dates, and methodologies.
- If the child has comorbid conditions, use condition-specific headings.
- If the report is short, collapse the structure into fewer sections while preserving the same logic: summary → evidence → interpretation → clinician questions → sources.

## HTML style standard

Reports should use a restrained, professional HTML design system, not ad-hoc styling.

Preferred style: **clean, modern clinical report** inspired by professional health platforms. Use the 🧠 symbol sparingly as a brand marker in the report heading/cover area:

- white background;
- near-black text;
- generous whitespace;
- strong typographic hierarchy;
- card-based sections;
- subtle shadow/border treatment;
- compact metric/status cards where useful;
- clear source/caveat callouts;
- print-aware A4 layout;
- no decorative clutter, gradients, emoji-heavy headings, or amateur dashboard styling.

Minimum HTML requirements:

- standalone HTML file with embedded CSS;
- responsive screen layout;
- print stylesheet using A4-friendly margins;
- table of contents for long reports;
- clear disclaimer/caveat callout near the top;
- distinct visual treatment for source facts, interpretation, and action/discussion items;
- sources section at the end;
- footer with generation date and "not medical advice" note.

Use [`templates/report.html`](templates/report.html) as the baseline HTML structure and [`docs/report-generation.md`](docs/report-generation.md) for detailed generation rules.
