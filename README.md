# BioFlow

## Fault-Tolerant Bioprocess Data Analysis Pipeline

BioFlow is a Python-based bioprocess analytics pipeline designed to ingest, validate, clean, analyze, and interpret bioreactor process data.

The project compares experimental bioprocess conditions against reference processes, detects significant deviations in important process variables, assigns biological interpretations, and ranks process conditions based on their overall impact.

BioFlow also uses DBOS to demonstrate durable workflow execution and recovery after process interruption.

---

## Project Overview

The pipeline analyzes bioreactor measurements including:

- Viable Cell Concentration (VCC)
- Viability
- IgG production
- Glucose
- Lactate
- Glutamine
- Glutamate

The experimental conditions include nutrient modifications, feed changes, and pH changes.

---

## Workflow

```text
Raw Bioreactor CSV Data
          |
          v
Data Ingestion
          |
          v
Validation & Cleaning
          |
          v
Feature Extraction
          |
          v
Reference Comparison
          |
          v
Deviation Detection
          |
          v
Process Impact Scoring
          |
          v
Biological Interpretation
          |
          v
Visualization
          |
          v
DBOS Fault Recovery
