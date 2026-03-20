import json
from pathlib import Path
from jinja2 import Template
import sys

# Fix path
sys.path.append(str(Path(__file__).parent.parent / "src"))
from config import LATEX_DIR, SRC_DIR

def export_hazop_latex():
    print("=== Generating LaTeX Section for HAZOP ===")
    template_path = SRC_DIR / "templates" / "hazop_section.tex.j2"
    with open(template_path, 'r') as f:
        template = Template(f.read())
        
    hazop_reports_dir = Path(__file__).parent.parent / "output" / "hazop" / "reports"
    all_reports = []
    for report_file in hazop_reports_dir.glob("*.json"):
        with open(report_file, 'r') as rf:
            all_reports.append(json.load(rf))
            
    if not all_reports:
        print("[WARN] No HAZOP reports found in output/hazop/reports/")
        return
        
    output_tex = template.render(results=all_reports)
    
    with open(LATEX_DIR / "hazop_section.tex", 'w') as f:
        f.write(output_tex)
        
    print(f"✓ HAZOP LaTeX section saved to {LATEX_DIR / 'hazop_section.tex'}")

if __name__ == "__main__":
    export_hazop_latex()
