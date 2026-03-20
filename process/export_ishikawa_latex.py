import json
from pathlib import Path
from jinja2 import Template
import sys

# Fix path
sys.path.append(str(Path(__file__).parent.parent / "src"))
from config import REPORTS_DIR, LATEX_DIR, SRC_DIR

def export_latex():
    print("=== Generating LaTeX Section for Ishikawa ===")
    template_path = SRC_DIR / "templates" / "ishikawa_section.tex.j2"
    with open(template_path, 'r') as f:
        template = Template(f.read())
        
    all_reports = []
    for report_file in REPORTS_DIR.glob("*.json"):
        with open(report_file, 'r') as rf:
            all_reports.append(json.load(rf))
            
    if not all_reports:
        print("[WARN] No reports found in output/ishikawa/reports/")
        return
        
    output_tex = template.render(results=all_reports)
    
    with open(LATEX_DIR / "ishikawa_section.tex", 'w') as f:
        f.write(output_tex)
        
    print(f"✓ LaTeX section saved to {LATEX_DIR / 'ishikawa_section.tex'}")

if __name__ == "__main__":
    export_latex()
