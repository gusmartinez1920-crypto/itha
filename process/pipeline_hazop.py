import sys
import os
from pathlib import Path
import json

# Fix path to include src
sys.path.append(str(Path(__file__).parent.parent / "src"))

from config import SRC_DIR
from dspy_setup import setup_dspy
from modules.hazop_module import HazopAnalyst

def run_hazop_pipeline():
    print("=== ITHA HAZOP Pipeline Started ===")
    setup_dspy()
    
    hazop_analyst = HazopAnalyst()
    
    # Paths
    triz_reports_dir = Path(__file__).parent.parent / "output" / "triz" / "reports"
    hazop_reports_dir = Path(__file__).parent.parent / "output" / "hazop" / "reports"
    hazop_reports_dir.mkdir(parents=True, exist_ok=True)
    
    # Define HAZOP Matrix (Guide Word + Parameter)
    hazop_matrix = [
        ("MORE", "TEMPERATURE", "Extrusion/Mixing"),
        ("LESS", "STABILITY", "Storage/Shelf-life"),
        ("MORE", "VISCOSITY", "Flow/Transport")
    ]
    
    triz_reports = list(triz_reports_dir.glob("*.json"))
    
    if not triz_reports:
        print("[WARN] No TRIZ reports found. Run Phase 2 first.")
        return

    for report_file in triz_reports:
        print(f"  - Risk Analysis for: {report_file.name}")
        with open(report_file, 'r') as f:
            triz_data = json.load(f)
            
        compound_name = triz_data.get("compound_name", "Unknown")
        strategy = triz_data.get("resolution_summary", "")
        
        all_deviations = []
        for guide, param, node in hazop_matrix:
            print(f"    - Analyzing {guide} {param} at {node}...")
            try:
                res = hazop_analyst.forward(
                    compound_name=compound_name,
                    innovation_strategy=strategy,
                    process_node=node,
                    guide_word=guide,
                    parameter=param
                )
                
                deviation_data = {
                    "node": node,
                    "guide_word": guide,
                    "parameter": param,
                    "deviation": res.deviation_scenario,
                    "consequences": res.potential_consequences,
                    "safeguards": res.recommended_safeguards
                }
                all_deviations.append(deviation_data)
                
            except Exception as e:
                print(f"      ✗ Error: {e}")

        # Save HAZOP report
        hazop_report = {
            "compound_name": compound_name,
            "compound_type": triz_data.get("compound_type", ""),
            "innovation_strategy": strategy,
            "hazop_results": all_deviations
        }
        
        tag = compound_name.replace(' ', '_')
        output_path = hazop_reports_dir / f"{tag}_hazop.json"
        with open(output_path, 'w') as out:
            json.dump(hazop_report, out, indent=4)
        print(f"    ✓ HAZOP report saved to {output_path.name}")

    print("\n=== HAZOP Pipeline Completed Successfully ===")

if __name__ == "__main__":
    run_hazop_pipeline()
