# ITHA Framework: Integrated Sustainable Material Substitution

**ITHA** (**I**shikawa · **T**RIZ · **H**AZOP · **A**HP) is an advanced agentic AI framework designed to accelerate the substitution of hazardous chemical compounds with sustainable and safe alternatives.

By integrating Root Cause Analysis, Systematic Innovation, Process Safety, and Multi-Criteria Decision Making, ITHA provides a robust, data-driven methodology for material substitution in industries such as PVC/Polymers and Cosmetics.

---

## 🎨 Framework Overview

The framework operates in four distinct phases, orchestrated by **DSPy** and powered by local **Ollama** LLMs:

1. **Ishikawa (Phase I - Root Cause Analysis)**: Identifies the 6M categories (Material, Method, Machine, Manpower, Measurement, Mother Nature) that prevent sustainable substitution.
2. **TRIZ (Phase II - Systematic Innovation)**: Resolves technical contradictions identified in Phase I using the 40 Inventive Principles.
3. **HAZOP (Phase III - Process Safety)**: Analyzes operational risks of the proposed innovation (deviations, consequences, and safeguards).
4. **AHP (Phase IV - Decision Making)**: Synthesizes findings into actionable scores for Sustainability, Feasibility, and Safety.

---

## 🚀 Quick Start (Step-by-Step)

### 1. Prerequisites

- **Docker & Docker Compose**: Installed on your system.
- **Python 3.10+**: For local development.
- **Ollama**: Installed and running locally (default model: `llama3`).

### 2. Environment Setup

Clone the repository and create a `.env` file:

```bash
OLLAMA_API_BASE=http://localhost:11434
LLM_MODEL=ollama/llama3
```

### 3. Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

### 4. Running the Pipeline

You can run the analysis for specific case studies:

- **Plasticizers Analysis**:

  ```bash
  python process/itha_pipeline.py --case CASE_PLASTICIZERS --limit 30
  ```

- **Preservatives Analysis**:

  ```bash
  python process/itha_pipeline.py --case CASE_PRESERVATIVES --limit 28
  ```

### 5. Consolidation of Results

After running the pipelines, aggregate all results into a final report:

```bash
python process/consolidate_results.py
```

---

## 🐳 Running with Docker

ITHA is fully containerized. To run the entire analysis pipeline in a controlled environment:

```bash
docker compose -f docker/docker-compose.yml up itha-pipeline
```

---

## 📂 Project Structure

- `src/modules/`: DSPy modules for Ishikawa, TRIZ, HAZOP, and AHP.
- `src/signatures/`: Definition of AI input/output structures.
- `process/`: Pipeline orchestration and consolidation logic.
- `input/`: Case study definitions and compound datasets (CSVs).
- `output/`: Generated JSON reports, fishbone diagrams, and final summaries.
- `tests/`: Unit and integration tests for each phase.

---

## 📊 Results and Verification

The framework has been validated across **58 compounds**. Results include:

- **Full Analytical Reports**: [JSON] Detailed reasoning for each phase.
- **Fishbone Diagrams**: [PNG] Visual representation of root causes.
- **Consolidated Ranking**: [CSV/MD] Final multi-criteria scores.

Check the `output/final_summary_report.md` for the latest ranking of candidates.

---

## 🛠️ Contribution and Extension

To add a new case study:

1. Add the compound dataset (CSV) to `input/`.
2. Update `input/case_studies/ishikawa_cases.json` with the new problem statement.
3. Run the pipeline as shown in the Step-by-Step guide.

---

**Developed for Advanced Agentic Coding - sustainable material innovation through AI.**
