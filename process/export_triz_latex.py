import json
from pathlib import Path
from jinja2 import Template
import sys

# Fix path
sys.path.append(str(Path(__file__).parent.parent / "src"))
from config import LATEX_DIR, SRC_DIR

def export_triz_latex():
    print("=== Generating LaTeX Section for TRIZ ===")
    template_path = SRC_DIR / "templates" / "triz_section.tex.j2"
    with open(template_path, 'r') as f:
        template = Template(f.read())
        
    triz_reports_dir = Path(__file__).parent.parent / "output" / "triz" / "reports"
    all_reports = []
    for report_file in triz_reports_dir.glob("*.json"):
        with open(report_file, 'r') as rf:
            all_reports.append(json.load(rf))
            
    if not all_reports:
        print("[WARN] No TRIZ reports found in output/triz/reports/")
        return
        
    output_tex = template.render(results=all_reports)
    
    with open(LATEX_DIR / "triz_section.tex", 'w') as f:
        f.write(output_tex)
        
    print(f"✓ TRIZ LaTeX section saved to {LATEX_DIR / 'triz_section.tex'}")

if __name__ == "__main__":
    export_triz_latex()
