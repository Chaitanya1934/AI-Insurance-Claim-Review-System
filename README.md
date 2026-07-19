![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![AI](https://img.shields.io/badge/AI-Multimodal-success)
![License](https://img.shields.io/badge/License-MIT-green)
# AI Insurance Claim Review System

An AI-powered multimodal claim verification system that analyzes insurance claims using visual evidence, user claim descriptions, historical patterns, and intelligent decision-making agents.

Built as part of **HackerRank Orchestrate 2026**, this project explores how AI agents and multimodal reasoning can improve the insurance claim review workflow by automating evidence validation, damage analysis, risk assessment, and final claim decisions.

---

## Overview

Traditional insurance claim processing requires manual inspection of images, documents, and user statements. This can be slow, inconsistent, and difficult to scale.

This project implements an AI-based review pipeline that evaluates:

- Submitted damage images
- User claim descriptions
- Claim history
- Evidence requirements
- Risk indicators

The system generates structured decisions explaining whether a claim is:

- Supported by evidence
- Contradicted by evidence
- Not enough information to decide

---

## Key Features

### Multimodal Damage Analysis

Analyzes uploaded claim images to identify:

- Object type
- Damaged component
- Visible issues
- Severity level
- Image validity

Supported categories:

- Cars
- Laptops
- Packages


---

### Multi-Agent Architecture

The solution follows an agent-based workflow where specialized components handle different responsibilities.

### Image Analyzer Agent

Responsible for:

- Processing visual evidence
- Detecting visible damage
- Identifying affected parts
- Estimating severity


### Evidence Validator Agent

Checks:

- Image quality
- Required evidence availability
- Whether submitted images satisfy claim requirements


### Risk Assessment Agent

Evaluates:

- User claim history
- Suspicious patterns
- Risk indicators


### Decision Engine

Combines outputs from all agents and produces:

- Claim decision
- Explanation
- Supporting evidence references

---

## System Workflow

```mermaid
flowchart TD
    A[User Claim + Images + User History]
    A --> B[Image Analysis Agent]
    B --> C[Evidence Validation Agent]
    C --> D[Risk Assessment Agent]
    D --> E[Decision Engine]
    E --> F[Final Claim Status]
    F --> G[Structured Explanation]
```
##  Output Schema

| Field | Description |
|--------|-------------|
| evidence_standard_met | Indicates whether sufficient evidence was provided |
| evidence_standard_met_reason | Explanation for the evidence validation decision |
| risk_flags | Detected suspicious patterns or anomalies |
| issue_type | Identified damage type |
| object_part | Affected component of the object |
| claim_status | Supported, Contradicted or Not Enough Information |
| claim_status_justification | AI-generated explanation behind the decision |
| supporting_image_ids | Images used as supporting evidence |
| valid_image | Indicates whether uploaded images are usable |
| severity | Estimated damage severity (Low / Medium / High) |

## Project Structure

AI-Insurance-Claim-Review-System

| Directory | Purpose |
|-----------|----------|
| code/agents | Core AI agents responsible for claim analysis |
| code/evaluation | Evaluation scripts and benchmarking |
| code/utils | Helper functions and utilities |
| code/main.py | Entry point of the application |
| README.md | Project documentation |
## Technologies Used

- Python
- Multimodal AI Models
- Large Language Models (LLMs)
- AI Agent Architecture
- Prompt Engineering
- Data Processing
- CSV Processing
- Automated Evaluation Pipelines


---

## AI Approach

The system uses a structured AI reasoning pipeline instead of a single model call.

The approach focuses on:

- Separating responsibilities between agents
- Improving explainability
- Reducing incorrect claim decisions
- Making outputs easier to evaluate


---

## Design Decisions

### Why Multi-Agent Architecture?

A single AI call can mix responsibilities and produce inconsistent reasoning.

Breaking the workflow into agents provides:

- Better modularity
- Easier debugging
- More explainable decisions
- Independent improvement of components


---

## Trade-Offs

### Accuracy vs Speed

More analysis steps improve reasoning quality but increase processing time.

### Automation vs Human Review

The system assists decision-making but complex insurance scenarios may still require human validation.

### Model Cost vs Performance

Higher capability multimodal models provide stronger reasoning but increase operational costs.

---

## Possible Improvements

Future enhancements:

- Real-time claim processing API
- Web dashboard
- Advanced fraud detection
- More object categories
- Larger evaluation dataset
- Model performance monitoring

---

## Learning Outcomes

Through this project, I explored:

- Building AI agent workflows
- Designing multimodal AI systems
- Handling real-world decision pipelines
- Evaluating AI-generated outputs
- Building explainable AI applications


---

## Author

Developed by **Chaitanya Rastogi**

Computer Science Undergraduate  
Interested in AI, Cloud Computing, and Scalable Software Systems

---

## License

This project is licensed under the MIT License.
