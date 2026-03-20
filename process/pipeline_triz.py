import sys
import os
from pathlib import Path
import json

# Fix path to include src
sys.path.append(str(Path(__file__).parent.parent / "src"))

from config import REPORTS_DIR, SRC_DIR, ISHIKAWA_OUT
from dspy_setup import setup_dspy
from modules.triz_module import TrizExpert

def run_triz_pipeline():
    print("=== ITHA TRIZ Pipeline Started ===")
    setup_dspy()
    
    # Path to TRIZ resources
    principles_path = SRC_DIR / "resources" / "triz_principles.json"
    triz_expert = TrizExpert(principles_path)
    
    # Target directory for TRIZ results
    triz_reports_dir = Path(__file__).parent.parent / "output" / "triz" / "reports"
    triz_reports_dir.mkdir(parents=True, exist_ok=True)
    
    # Read Ishikawa reports (Phase 1 results)
    ishikawa_reports = list(REPORTS_DIR.glob("*.json"))
    
    if not ishikawa_reports:
        print("[WARN] No Ishikawa reports found in output/ishikawa/reports/. Run Phase 1 first.")
        return

    for report_file in ishikawa_reports:
        print(f"  - Processing: {report_file.name}")
        with open(report_file, 'r') as f:
            data = json.load(f)
            
        compound_name = data.get("compound_name", "Unknown")
        contradiction = data.get("triz_contradiction", "")
        
        if not contradiction:
            print(f"    ✗ No contradiction found for {compound_name}. Skipping.")
            continue
            
        try:
            res = triz_expert.forward(
                compound_name=compound_name,
                compound_type=data.get("compound_type", ""),
                technical_contradiction=contradiction
            )
            
            # Combine Ishikawa data with TRIZ findings
            triz_data = {
                "compound_name": compound_name,
                "compound_type": data.get("compound_type", ""),
                "technical_contradiction": contradiction,
                "selected_principles": res.selected_principles,
                "innovative_solutions": res.innovative_solutions,
                "resolution_summary": res.resolution_summary
            }
            
            # Save TRIZ report
            tag = compound_name.replace(' ', '_')
            output_path = triz_reports_dir / f"{tag}_triz.json"
            with open(output_path, 'w') as out:
                json.dump(triz_data, out, indent=4)
            print(f"    ✓ TRIZ report saved to {output_path.name}")
            
        except Exception as e:
            print(f"    ✗ Error in TRIZ analysis for {compound_name}: {e}")

    print("\n=== TRIZ Pipeline Completed Successfully ===")

if __name__ == "__main__":
    run_triz_pipeline()
