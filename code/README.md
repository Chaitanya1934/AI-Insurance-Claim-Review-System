# Multi-Modal Evidence Review System

## Overview

This project verifies insurance damage claims using:

* Claim conversations
* Submitted images
* User claim history
* Evidence validation rules

Supported claim objects:

* Car
* Laptop
* Package

The system determines whether submitted evidence:

* Supports the claim
* Contradicts the claim
* Does not provide enough information

---

## Architecture

### Claim Analyzer

Extracts:

* claimed_issue
* claimed_part
* claim_summary

from the user conversation.

### Image Analyzer

Uses Gemini 2.5 Flash Vision to identify:

* issue_type
* object_part
* severity
* claim_object

from submitted images.

### Evidence Validator

Determines whether the image evidence is sufficient for evaluation.

### Risk Assessor

Uses historical user claim information to identify risk indicators.

### Decision Engine

Combines image and claim analysis to produce:

* supported
* contradicted
* not_enough_information

---

## Project Structure

```text
agents/
    claim_analyzer.py
    image_analyzer.py
    decision_engine.py
    evidence_validator.py
    risk_assessor.py

utils/
    gemini_client.py
    normalizer.py
    severity_rank.py

main.py
```

---

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Running the System

```bash
python main.py
```

Output file:

```text
dataset/output.csv
```

---

## Evaluation

Evaluation was performed using:

```text
dataset/sample_claims.csv
```

Operational analysis is documented in:

```text
evaluation/evaluation_report.md
```

---

## Features

* Multi-agent architecture
* Gemini Vision integration
* Multi-image support
* Damage classification
* Evidence validation
* User history risk assessment
* Decision generation
* Retry and fallback handling

---

## Final Output

The generated output includes:

* evidence_standard_met
* risk_flags
* issue_type
* object_part
* claim_status
* supporting_image_ids
* valid_image
* severity

for each claim in the dataset.
