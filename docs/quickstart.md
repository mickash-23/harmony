# Quickstart

## Getting started with ADHD Harmony

1. **Clone this repository** to your local machine.
2. **Create a private workspace** directory (e.g., `workspace/`) that is excluded from version control via `.gitignore`.
3. **Copy templates** from `templates/` into your private workspace.
4. **Fill out `USER.md`** with your child's basic profile information (age range, diagnosis date, clinical team, current medications).
5. **Configure your chosen AI-agent runtime** (Claude Code, Hermes, Manus, or equivalent) with `AGENTS.md` as the core instruction set.
6. **Upload existing documents** — diagnostic evaluations, IEP/504 plans, medication records, and therapy notes — into your private workspace.
7. **Begin daily tracking** using `symptom-tracker.md` and `medication-log.md` to record observations before asking the agent for trend summaries.
8. **Use Q&A** to clarify source material and prepare clinician questions, not to make medical decisions.
9. **Before appointments**, ask the agent to generate a consultation preparation summary from your recent tracking data.

Read [DISCLAIMER.md](../DISCLAIMER.md) before use.

## Minimum workspace structure

```
workspace/                          # Private, gitignored
├── USER.md                         # Child profile (from template)
├── ADHD_Journal.md                 # Daily journal (from template)
├── symptom-tracker.md              # Active symptom tracker
├── medication-log.md               # Active medication log
├── qa-log.md                       # Q&A history
├── records/                        # Uploaded documents
│   ├── evaluations/                # Diagnostic and psych evaluations
│   ├── school/                     # IEP, 504, report cards
│   ├── medication/                 # Prescriptions, pharmacy records
│   └── therapy/                    # Therapy and counseling notes
└── reports/                        # Generated reports
```

## Choosing a runtime

ADHD Harmony works with any AI-agent runtime that supports persistent instructions, workspace files, and tool use. See [runtime-compatibility.md](runtime-compatibility.md) for details on specific platforms.

### Claude Code (recommended for getting started)

1. Place `AGENTS.md` content into your Claude Code project instructions.
2. Keep your private workspace in a separate directory.
3. Add `.gitignore` entries before importing any real medical files.
4. Use the agent for organization, summarization, and question drafting — not for clinical decisions.

### Manus

1. Start a new Manus task and upload your ADHD Harmony files.
2. Share `AGENTS.md`, `IDENTITY.md`, and `SOUL.md` as project context.
3. Upload your child's documents and tracking files.
4. Interact with the agent for Q&A, tracking, and report generation.
