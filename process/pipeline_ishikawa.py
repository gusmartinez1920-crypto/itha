import sys
import os
from pathlib import Path
import json
import pandas as pd

# Fix path to include src
sys.path.append(str(Path(__file__).parent.parent / "src"))

from config import CASE_STUDIES_JSON, PLASTICIZERS_CSV, PRESERVATIVES_CSV, FIGURES_DIR, REPORTS_DIR
from dspy_setup import setup_dspy
from modules.ishikawa_module import IshikawaAnalyst
from modules.ishikawa_diagram import generate_fishbone_diagram

def run_pipeline():
    print("=== ITHA Ishikawa Pipeline Started ===")
    setup_dspy()
    analyst = IshikawaAnalyst()
    
    with open(CASE_STUDIES_JSON, 'r') as f:
        cases = json.load(f)
        
    for case in cases:
        print(f"\nProcessing Case Study: {case['name']}")
        csv_path = Path(__file__).parent.parent / "input" / "compounds" / case['compounds_file']
        df = pd.read_csv(csv_path)
        
        # Process top 3 compounds for demonstration/efficiency
        selection = df.head(3)
        
        for idx, row in selection.iterrows():
            compound_name = row['name']
            print(f"  - Analyzing: {compound_name}")
            
            try:
                res = analyst.forward(
                    compound_name=compound_name,
                    compound_type=case['id'],
                    problem_statement=case['problem_statement'],
                    chemical_context=f"Class: {row['class']}, Origin: {row['origin']}"
                )
                
                # Save results JSON
                report_path = REPORTS_DIR / f"{compound_name.replace(' ', '_')}_ishikawa.json"
                with open(report_path, 'w') as rf:
                    json.dump({k: getattr(res, k) for k in res.keys()}, rf, indent=4)
                
                # Generate Diagram
                fig_path = FIGURES_DIR / f"{compound_name.replace(' ', '_')}_fishbone.png"
                generate_fishbone_diagram(res, compound_name, fig_path)
                print(f"    ✓ Report and Diagram saved.")
                
            except Exception as e:
                print(f"    ✗ Error analyzing {compound_name}: {e}")

    print("\n=== Pipeline Completed Successfully ===")

if __name__ == "__main__":
    run_pipeline()
