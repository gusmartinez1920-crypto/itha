import json
from pathlib import Path
from jinja2 import Template
import sys

# Fix path
sys.path.append(str(Path(__file__).parent.parent / "src"))
from config import LATEX_DIR, SRC_DIR

def export_ahp_latex():
    print("=== Generating LaTeX Section for AHP ===")
    template_path = SRC_DIR / "templates" / "ahp_section.tex.j2"
    with open(template_path, 'r') as f:
        template = Template(f.read())
        
    ahp_reports_dir = Path(__file__).parent.parent / "output" / "ahp" / "reports"
    all_reports = []
    # Sort by global score descending
    files = list(ahp_reports_dir.glob("*.json"))
    for report_file in files:
        with open(report_file, 'r') as rf:
            all_reports.append(json.load(rf))
            
    all_reports.sort(key=lambda x: x.get('global_score', 0), reverse=True)
            
    if not all_reports:
        print("[WARN] No AHP reports found in output/ahp/reports/")
        return
        
    output_tex = template.render(results=all_reports)
    
    with open(LATEX_DIR / "ahp_section.tex", 'w') as f:
        f.write(output_tex)
        
    print(f"✓ AHP LaTeX section saved to {LATEX_DIR / 'ahp_section.tex'}")

if __name__ == "__main__":
    export_ahp_latex()
