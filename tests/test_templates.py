"""
Basic validation tests for ADHD Harmony templates and documentation.
Ensures all referenced files exist and templates contain required sections.
"""

import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_required_root_files_exist():
    """All required root-level files must be present."""
    required = [
        "README.md",
        "AGENTS.md",
        "IDENTITY.md",
        "SOUL.md",
        "REPORTS.md",
        "DISCLAIMER.md",
        "PRIVACY.md",
        "SECURITY.md",
        "TERMS.md",
        "LICENSE",
        ".gitignore",
    ]
    for filename in required:
        assert (ROOT / filename).exists(), f"Missing required file: {filename}"


def test_required_docs_exist():
    """All required documentation files must be present."""
    required = [
        "docs/quickstart.md",
        "docs/usage.md",
        "docs/symptom-medication-tracking.md",
        "docs/report-generation.md",
        "docs/runtime-compatibility.md",
        "docs/privacy-model.md",
        "docs/red-flags.md",
        "docs/school-documents.md",
    ]
    for filename in required:
        assert (ROOT / filename).exists(), f"Missing required doc: {filename}"


def test_required_templates_exist():
    """All required template files must be present."""
    required = [
        "templates/USER.md",
        "templates/ADHD_Journal.md",
        "templates/symptom-tracker.md",
        "templates/medication-log.md",
        "templates/qa-log.md",
        "templates/handoff.md",
        "templates/school-feedback.md",
        "templates/report.html",
    ]
    for filename in required:
        assert (ROOT / filename).exists(), f"Missing required template: {filename}"


def test_required_examples_exist():
    """All required example files must be present."""
    required = [
        "examples/README.md",
        "examples/anonymized-symptom-tracking.md",
        "examples/anonymized-medication-log.md",
        "examples/anonymized-qa.md",
        "examples/anonymized-journal.md",
    ]
    for filename in required:
        assert (ROOT / filename).exists(), f"Missing required example: {filename}"


def test_agents_contains_boundaries():
    """AGENTS.md must contain boundary instructions."""
    content = (ROOT / "AGENTS.md").read_text()
    assert "Do not diagnose" in content
    assert "Do not recommend treatment" in content
    assert "emergency" in content.lower()


def test_disclaimer_contains_required_warnings():
    """DISCLAIMER.md must contain key safety warnings."""
    content = (ROOT / "DISCLAIMER.md").read_text()
    assert "not medical advice" in content.lower()
    assert "not diagnosis" in content.lower()
    assert "emergency" in content.lower()


def test_report_template_is_valid_html():
    """Report template must be a valid HTML file with required elements."""
    content = (ROOT / "templates/report.html").read_text()
    assert "<!doctype html>" in content.lower() or "<!DOCTYPE html>" in content
    assert "<html" in content
    assert "</html>" in content
    assert "Not medical advice" in content or "not medical advice" in content


def test_symptom_tracker_contains_check_in_prompts():
    """Symptom tracker template must contain check-in prompt templates."""
    content = (ROOT / "templates/symptom-tracker.md").read_text()
    assert "Morning" in content
    assert "Evening" in content
    assert "1-10" in content


def test_no_real_patient_data_in_examples():
    """Example files must not contain patterns suggesting real patient data."""
    examples_dir = ROOT / "examples"
    suspicious_patterns = [
        "SSN",
        "social security",
        "date of birth:",  # with actual date
        "insurance",
        "policy number",
    ]
    for example_file in examples_dir.glob("*.md"):
        content = example_file.read_text().lower()
        for pattern in suspicious_patterns:
            assert pattern.lower() not in content, (
                f"Suspicious pattern '{pattern}' found in {example_file.name}"
            )


if __name__ == "__main__":
    test_required_root_files_exist()
    test_required_docs_exist()
    test_required_templates_exist()
    test_required_examples_exist()
    test_agents_contains_boundaries()
    test_disclaimer_contains_required_warnings()
    test_report_template_is_valid_html()
    test_symptom_tracker_contains_check_in_prompts()
    test_no_real_patient_data_in_examples()
    print("All tests passed!")
