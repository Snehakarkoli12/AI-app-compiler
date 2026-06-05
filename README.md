# AI App Compiler

Convert natural language product requirements into validated, executable application architectures using a compiler-inspired multi-stage pipeline.

---

# Overview

This project treats natural language specifications as uncompiled source code.

Instead of relying on a single LLM prompt, the system decomposes generation into deterministic compiler-style passes that progressively transform user intent into structured application artifacts.

The generated output includes:

- Database schema
- API routes
- UI structure
- Authentication modules
- Validation metadata
- Runtime verification artifacts

The system is designed to emphasize:

- reliability
- schema consistency
- repairability
- deterministic generation
- execution awareness

---

# Problem Statement

Modern LLM-based app generation systems often fail because they rely on:

- single-shot prompting
- unconstrained generation
- weak validation
- no execution verification

This project addresses those limitations by introducing a modular compiler architecture with validation and repair stages.

---

# System Architecture

```text
Natural Language Specification
                ↓
        Intent Extraction Pass
                ↓
        System Design Pass
                ↓
        Schema Generation Pass
                ↓
         Validation Engine
                ↓
          Repair Engine
                ↓
      Runtime Verification
                ↓
      Executable Artifacts
```

---

# Multi-Stage Compiler Pipeline

## 1. Intent Extraction Pass

### Purpose

Convert unstructured natural language into a structured intermediate representation.

### Extracts

- entities
- features
- application type
- relationships

### Example

Input:

```text
Build a CRM with customers and deals tables.
```

Output:

```json
{
  "app_type": "CRM",
  "entities": ["customers", "deals"],
  "features": ["dashboard", "secure_api"]
}
```

---

## 2. System Design Pass

### Purpose

Convert extracted intent into architectural modules.

### Generates

- auth modules
- dashboard systems
- management services
- feature boundaries

### Example

```json
{
  "modules": [
    "auth",
    "dashboard",
    "customer_management",
    "deal_management"
  ]
}
```

---

## 3. Schema Generation Pass

### Purpose

Generate structured application schemas.

### Produces

- database schema
- API routes
- UI configuration
- auth structures

### Example

```json
{
  "tables": [
    {
      "name": "customers",
      "fields": ["id", "name", "email"]
    }
  ]
}
```

---

## 4. Validation Engine

### Purpose

Detect structural inconsistencies across generated artifacts.

### Checks

- JSON validity
- schema consistency
- DB relation integrity
- API route correctness
- runtime safety

### Example validations

- API fields must match DB schema
- UI references must exist
- auth routes must be protected

---

## 5. Automated Repair Engine

### Purpose

Recover from invalid or incomplete generations.

### Handles

- malformed JSON
- hallucinated fields
- missing schema keys
- invalid relationships
- provider failures
- parsing failures

Instead of regenerating the entire system, targeted repair is performed whenever possible.

---

## 6. Runtime Verification

### Purpose

Ensure generated output is executable.

The runtime verifier simulates generation targets and validates:

- schema completeness
- executable artifact generation
- structural integrity

This ensures the system produces execution-aware outputs rather than static text.

---

# Reliability Features

## Deterministic Architecture

The system minimizes randomness through:

- modular generation stages
- strict schema validation
- deterministic enrichment
- fallback intermediate representations

---

## Fallback Recovery System

The compiler automatically handles:

- rate limits
- invalid model outputs
- parsing failures
- schema mismatches

Fallback IR activation guarantees system continuity during provider instability.

---

## Structured Validation

All outputs are validated against strict Pydantic schemas to ensure:

- type safety
- required fields
- cross-layer consistency

---

# Tech Stack

Built using:

- Python
- Streamlit
- Pydantic v2
- AsyncIO
- Pytest

---

# Project Structure

```text
Api_app_compiler/
│
├── config/
├── core/
│   ├── compiler.py
│   ├── enrichers.py
│   └── pipeline/
│
├── engines/
│   ├── runtime.py
│   └── dependency.py
│
├── schemas/
├── tests/
├── evaluation/
├── main.py
└── README.md
```

---

# Running The Project

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Environment

Windows:

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Streamlit App

```bash
streamlit run main.py
```

---

## Run Tests

```bash
python -m pytest -v -s tests/test_compiler_matrix.py
```

---

# Evaluation Framework

The project includes:

- real-world prompts
- vague prompts
- conflicting prompts
- incomplete requirements

## Metrics Tracked

- success rate
- repair attempts
- validation failures
- latency

---

# Example Output

```json
{
  "status": "success",
  "checks": [
    "DB relation valid",
    "API routes valid",
    "Dashboard route secured"
  ]
}
```

---

# Key Design Decisions

## Why Compiler Architecture?

Single-prompt systems are difficult to control and validate.

Compiler-style decomposition improves:

- observability
- repairability
- consistency
- deterministic behavior

---

## Why Validation + Repair?

LLM outputs are inherently probabilistic.

Validation and targeted repair significantly improve:

- reliability
- schema safety
- execution readiness

---

## Why Runtime Verification?

Generating JSON alone is insufficient.

The system validates whether generated artifacts are structurally executable.

---

# Future Improvements

- Full frontend code generation
- ORM model generation
- OpenAPI specification export
- Dockerized runtime execution
- Graph-based dependency resolution
- Multi-model orchestration

---

# Conclusion

This project demonstrates a compiler-inspired approach to AI-assisted software generation focused on:

- reliability
- structured generation
- validation
- repairability
- execution awareness

The primary goal is not merely generating text, but engineering a controllable and verifiable software generation system.