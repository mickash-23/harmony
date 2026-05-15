# Privacy Model

## Public repository

The public repository contains only generic instructions, templates, and synthetic examples. It does not contain real medical records, educational documents, evaluation reports, or personal identifiers.

## Private workspace

Actual use of ADHD Harmony will involve creating a private workspace containing your child's real medical and educational data. This workspace must remain outside version control and must never be committed to a public repository.

## LLM and runtime privacy

A local workspace protects you from accidentally publishing private files. It does not by itself guarantee privacy from your chosen model provider or runtime. Users should assume that medical records, educational documents, and other sensitive information shared with an external AI service are being disclosed to that service, and should only do so if they understand and accept the privacy implications.

Local-only privacy claims are valid only when using genuinely local models, local runtime, and local storage with no external API calls.

## Children's data

ADHD Harmony is designed for use with children's medical and educational data, which may be subject to additional privacy protections under laws such as FERPA (educational records), HIPAA (medical records), and COPPA (children's online privacy). Users are responsible for understanding and complying with applicable privacy laws in their jurisdiction.

## Do not commit

- Medical records or evaluation reports
- IEP or 504 plan documents
- School report cards or teacher feedback
- Therapy or counseling notes
- Medication prescriptions or pharmacy records
- Symptom/medication diaries containing real data
- Personal identifiers
- API keys or tokens
- Exported reports containing real patient data
