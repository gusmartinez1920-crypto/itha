import sys
import os
from pathlib import Path
import json

# Fix path to include src
sys.path.append(str(Path(__file__).parent.parent / "src"))

from dspy_setup import setup_dspy
from modules.ahp_module import AhpDecisionMaker

def run_ahp_pipeline():
    print("=== ITHA AHP Decison Pipeline Started ===")
    setup_dspy()
    
    decision_maker = AhpDecisionMaker()
    
    # Paths
    output_dir = Path(__file__).parent.parent / "output"
    ishikawa_dir = output_dir / "ishikawa" / "reports"
    triz_dir = output_dir / "triz" / "reports"
    hazop_dir = output_dir / "hazop" / "reports"
    
    ahp_reports_dir = output_dir / "ahp" / "reports"
    ahp_reports_dir.mkdir(parents=True, exist_ok=True)
    
    # Find all unique compounds across reports
    compounds = set([f.name.replace("_ishikawa.json", "") for f in ishikawa_dir.glob("*.json")])
    
    if not compounds:
        print("[WARN] No reports found to analyze. Run previous phases first.")
        return

    for tag in compounds:
        print(f"  - Final Evaluation for: {tag}")
        
        # Load reports
        ishikawa_data, triz_data, hazop_data = {}, {}, {}
        
        ishikawa_f = ishikawa_dir / f"{tag}_ishikawa.json"
        if ishikawa_f.exists():
            with open(ishikawa_f, 'r') as f: ishikawa_data = json.load(f)
            
        triz_f = triz_dir / f"{tag}_triz.json"
        if triz_f.exists():
            with open(triz_f, 'r') as f: triz_data = json.load(f)
            
        hazop_f = hazop_dir / f"{tag}_hazop.json"
        if hazop_f.exists():
            with open(hazop_f, 'r') as f: hazop_data = json.load(f)

        # Synthesize summaries for the LLM
        ishikawa_sum = f"Primary Root Cause: {ishikawa_data.get('primary_root_cause', 'N/A')}. Barries: 6M analysis identified issues in {ishikawa_data.get('cause_material', 'N/A')} and {ishikawa_data.get('cause_method', 'N/A')}."
        triz_sum = f"Innovaton: {triz_data.get('resolution_summary', 'N/A')}. Principles: {triz_data.get('selected_principles', 'N/A')}."
        
        hazop_results = hazop_data.get("hazop_results", [])
        hazop_sum = "; ".join([f"{d['parameter']} at {d['node']}: {d['consequences']}" for d in hazop_results])

        try:
            res = decision_maker.forward(
                compound_name=tag,
                ishikawa_report=ishikawa_sum,
                triz_report=triz_sum,
                hazop_report=hazop_sum
            )
            
            # Weighted Calculation
            weights = {"sustainability": 0.4, "feasibility": 0.3, "safety": 0.3}
            # Handle float conversion (DSPy outputs might be strings)
            s_tox = float(res.score_sustainability)
            s_fea = float(res.score_feasibility)
            s_saf = float(res.score_safety)
            
            global_score = (s_tox * weights["sustainability"] + 
                            s_fea * weights["feasibility"] + 
                            s_saf * weights["safety"])
            
            ahp_report = {
                "compound_name": tag.replace('_', ' '),
                "compound_type": ishikawa_data.get("compound_type", ""),
                "score_sustainability": s_tox,
                "score_feasibility": s_fea,
                "score_safety": s_saf,
                "global_score": round(global_score, 2),
                "verdict": res.final_recommendation,
                "rationale": res.justification_summary
            }
            
            output_path = ahp_reports_dir / f"{tag}_ahp.json"
            with open(output_path, 'w') as out:
                json.dump(ahp_report, out, indent=4)
            print(f"    ✓ AHP report saved to {output_path.name} (Global Score: {global_score:.2f})")

        except Exception as e:
            print(f"      ✗ Error synthesizing {tag}: {e}")

    print("\n=== AHP Pipeline Completed Successfully ===")

if __name__ == "__main__":
    run_ahp_pipeline()
