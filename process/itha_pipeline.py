import sys
import os
import json
import pandas as pd
from pathlib import Path
from tqdm import tqdm

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from config import CASE_STUDIES_JSON, INPUT_DIR, OUTPUT_DIR, REPORTS_DIR
from dspy_setup import setup_dspy
from modules.ishikawa_module import IshikawaAnalyst
from modules.triz_module import TrizExpert
from modules.hazop_module import HazopAnalyst
from modules.ahp_module import AhpDecisionMaker
from modules.ishikawa_diagram import generate_fishbone_diagram

def run_itha_pipeline(case_id=None, limit=2):
    print("🚀 Starting ITHA Integrated Pipeline")
    setup_dspy()
    
    # Initialize Modules
    ishikawa = IshikawaAnalyst()
    triz = TrizExpert(Path(__file__).parent.parent / "src" / "resources" / "triz_principles.json")
    hazop = HazopAnalyst()
    ahp = AhpDecisionMaker()
    
    # Load Case Studies
    with open(CASE_STUDIES_JSON, 'r') as f:
        all_cases = json.load(f)
        
    cases_to_run = [c for c in all_cases if c['id'] == case_id] if case_id else all_cases
    
    for case in cases_to_run:
        print(f"\n📂 Case: {case['name']}")
        csv_path = INPUT_DIR / "compounds" / case['compounds_file']
        df = pd.read_csv(csv_path)
        
        # Limit for demo/efficiency
        selection = df.head(limit)
        
        for _, row in tqdm(selection.iterrows(), total=len(selection), desc="Analyzing Compounds"):
            compound_name = row['name']
            safe_name = compound_name.replace(" ", "_").replace("/", "-")
            
            try:
                # 1. Ishikawa
                res_ish = ishikawa(
                    compound_name=compound_name,
                    compound_type=case['id'],
                    problem_statement=case['problem_statement'],
                    chemical_context=f"Class: {row.get('class','')}, Origin: {row.get('origin','')}"
                )
                
                # 2. TRIZ
                res_triz = triz(
                    compound_name=compound_name,
                    compound_type=case['id'],
                    technical_contradiction=res_ish.triz_contradiction
                )
                
                # 3. HAZOP (One representative node for summary)
                res_haz = hazop(
                    compound_name=compound_name,
                    innovation_strategy=res_triz.resolution_summary,
                    process_node="Primary Mixing/Industrial Processing",
                    guide_word="MORE",
                    parameter="Temperature"
                )
                
                # 4. AHP Synthesis
                res_ahp = ahp(
                    compound_name=compound_name,
                    ishikawa_report=res_ish.primary_root_cause,
                    triz_report=res_triz.resolution_summary,
                    hazop_report=f"Deviation: {res_haz.deviation_scenario}. Guard: {res_haz.recommended_safeguards}"
                )
                
                # --- Save Results ---
                case_out_dir = OUTPUT_DIR / case['id'].lower()
                case_out_dir.mkdir(parents=True, exist_ok=True)
                
                final_report = {
                    "compound": compound_name,
                    "ishikawa": {k: getattr(res_ish, k) for k in res_ish.keys()},
                    "triz": {k: getattr(res_triz, k) for k in res_triz.keys()},
                    "hazop": {k: getattr(res_haz, k) for k in res_haz.keys()},
                    "ahp": {k: getattr(res_ahp, k) for k in res_ahp.keys()}
                }
                
                with open(case_out_dir / f"{safe_name}_full.json", 'w') as f:
                    json.dump(final_report, f, indent=4)
                    
                # Diagram
                fig_path = case_out_dir / f"{safe_name}_fishbone.png"
                generate_fishbone_diagram(res_ish, compound_name, fig_path)
                
            except Exception as e:
                print(f"Error processing {compound_name}: {e}")

    print("\n✅ ITHA Pipeline Completed.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", type=str, default=None)
    parser.add_argument("--limit", type=int, default=2)
    args = parser.parse_args()
    
    run_itha_pipeline(case_id=args.case, limit=args.limit)
