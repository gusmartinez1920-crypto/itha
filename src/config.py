from pathlib import Path
import os

# ── Paths ─────────────────────────────────────────────────────────────────
ROOT        = Path(__file__).parent.parent
INPUT_DIR   = ROOT / "input"
OUTPUT_DIR  = ROOT / "output"
SRC_DIR     = ROOT / "src"

# Data Files
PLASTICIZERS_CSV = INPUT_DIR / "compounds" / "library_plasticizers_30.csv"
PRESERVATIVES_CSV = INPUT_DIR / "compounds" / "library_preservatives_28.csv"
CASE_STUDIES_JSON = INPUT_DIR / "case_studies" / "ishikawa_cases.json"

# Output dirs
ISHIKAWA_OUT = OUTPUT_DIR / "ishikawa"
FIGURES_DIR  = ISHIKAWA_OUT / "figures"
REPORTS_DIR  = ISHIKAWA_OUT / "reports"
LATEX_DIR    = OUTPUT_DIR / "latex" / "sections"

for d in [FIGURES_DIR, REPORTS_DIR, LATEX_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# ── Model ──────────────────────────────────────────────────────────────────
DEFAULT_LLM_MODEL = "ollama/llama3"

# ── Case Study Constants ──────────────────────────────────────────────────
PROBLEM_ENVIRONMENTAL_TOX = "Environmental toxicity and barrier to sustainable substitution"
PROBLEM_HUMAN_SAFETY = "Human health safety concerns and endocrine disruption"
