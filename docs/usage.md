# Usage Guide

## Common workflows

ADHD Harmony supports the following core workflows for parents managing their child's ADHD care.

### 1. Structured Q&A over documents

Upload your child's evaluation reports, IEP documents, medication records, or therapy notes, then ask the agent questions. The agent answers using only the provided documents, citing sources and noting uncertainty.

**Example questions:**
- "What did the neuropsychological evaluation say about his working memory?"
- "How do the Vanderbilt scores from the teacher compare to the parent scores?"
- "What accommodations are currently listed in the 504 plan?"
- "Are there any contradictions between the psychiatrist's notes and the psychologist's evaluation?"

### 2. Daily symptom and medication tracking

Use the check-in templates in `templates/symptom-tracker.md` and `templates/medication-log.md` to record daily observations. The agent converts brief entries into structured diary records and maintains trend summaries.

**Example daily entry:**
> "Today was rough. Medication at 7:30am. By 3pm it had worn off. Couldn't do homework, lots of fidgeting. Appetite was low at lunch but ate well at dinner. Bedtime was a struggle — took 45 min to fall asleep. Teacher said he was distracted in afternoon classes."

The agent will parse this into structured fields: medication timing, effectiveness window, behavioral observations, appetite, sleep, and school feedback.

### 3. Consultation preparation

Before a clinician appointment, ask the agent to review recent tracking data and generate a consultation summary. The agent produces a prioritized list of topics, questions, and supporting data points.

**Example request:**
- "Prepare a summary for our psychiatrist appointment on Friday. Focus on the last 3 weeks of medication tracking."
- "Generate questions for the IEP meeting based on recent teacher feedback and our tracking data."

### 4. Document organization and timeline building

Upload documents over time and ask the agent to maintain a chronological timeline of your child's ADHD journey. The agent tracks key events: diagnosis, medication changes, evaluation results, school accommodation updates, and therapy milestones.

### 5. Report generation

Ask the agent to compile a comprehensive report covering a specific time period or topic. Reports follow the structure defined in `REPORTS.md` and use the HTML template in `templates/report.html`.

## Q&A answer pattern

When answering a question, the agent should:

1. Identify which source documents are relevant.
2. Summarize what the sources say, citing specific documents.
3. Note any contradictions or gaps between sources.
4. Distinguish facts from interpretation.
5. Suggest follow-up questions for the clinician or educator.
6. State what information is missing or uncertain.

## Structured check-in entry schema

Each daily check-in entry should capture:

| Field | Description |
|-------|-------------|
| Date | Entry date |
| Medication | Name, dose, timing for each medication taken |
| Inattention (1-10) | Parent-observed inattention level |
| Hyperactivity (1-10) | Parent-observed hyperactivity level |
| Impulsivity (1-10) | Parent-observed impulsivity level |
| Emotional regulation (1-10) | Parent-observed emotional regulation |
| Sleep | Bedtime, time to fall asleep, wakings, wake time, total hours |
| Appetite | Breakfast, lunch, dinner intake levels |
| School feedback | Teacher reports, homework completion, classroom behavior |
| Social | Peer interactions, conflicts, cooperative play |
| Exercise | Type and duration of physical activity |
| Side effects | Any observed medication side effects |
| Notable events | Positive moments, incidents, or concerns |
| Clinician questions | Any questions this entry raises for the care team |
| Agent trend note | Cautious, source-grounded summary only |
