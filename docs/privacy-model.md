# Privacy Model

## Public repository

The public repository contains only generic instructions, templates, and synthetic examples. It does not contain real medical records, educational documents, evaluation reports, or personal identifiers.

## Private workspace

Actual use of ADHD Harmony involves creating a private workspace containing your child's real data. This workspace must remain outside version control. The `.gitignore` file is pre-configured to exclude common private file patterns, but users should verify their setup before any commit.

## LLM and runtime privacy

A local workspace prevents accidental publication. It does not prevent data disclosure to your chosen AI provider. When you submit a document to an LLM, that document is being sent to the provider's servers (unless you are using a fully local model).

Users should:

1. Understand their AI provider's data retention and training policies.
2. Consider whether their provider's terms are acceptable for children's medical data.
3. Use local models when maximum privacy is required.
4. Never assume that "local workspace" means "private from the AI provider."

## Children's data considerations

Children's medical and educational data may be subject to heightened privacy protections. Users should be aware of applicable laws in their jurisdiction, which may include HIPAA, FERPA, COPPA, GDPR, or equivalent regulations.
