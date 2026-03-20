import sys
import os
from pathlib import Path
import json
import pandas as pd
import dspy

# Fix path to include src
sys.path.append(str(Path(__file__).parent.parent / "src"))

from config import CASE_STUDIES_JSON, PLASTICIZERS_CSV, PRESERVATIVES_CSV, FIGURES_DIR, REPORTS_DIR
from modules.ishikawa_module import IshikawaAnalyst
from modules.ishikawa_diagram import generate_fishbone_diagram

# Mock LM
class DummyLM(dspy.LM):
    def __init__(self, **kwargs):
        super().__init__("ollama/llama3", **kwargs)
        self.provider = "ollama"
    
    def __call__(self, prompt=None, messages=None, **kwargs):
        # Determine if it's plasticizer or preservative based on prompt
        is_preservative = "CASE_PRESERVATIVES" in str(prompt) or "CASE_PRESERVATIVES" in str(messages)
        
        if is_preservative:
            resp = {
                "reasoning": "Preservative substitution is blocked by efficacy requirements.",
                "cause_material": "High purity of bio-based organic acids required for stability.",
                "cause_method": "Complex mixing protocols for aqueous formulations.",
                "cause_machine": "Reactor corrosion from lower pH of organic acids.",
                "cause_manpower": "Need for micro-biology training for preservative testing.",
                "cause_measurement": "Analytical precision in MIC (Minimum Inhibitory Concentration).",
                "cause_mother_nature": "Ecological impact of synthetic parabens in wastewater.",
                "primary_root_cause": "Unstable efficacy of bio-alternatives at neutral pH.",
                "triz_contradiction": "Safety vs Antimicrobial Efficacy"
            }
        else:
            resp = {
                "reasoning": "Plasticizer substitution is blocked by migration properties.",
                "cause_material": "High migration of ATBC in flexible PVC.",
                "cause_method": "Extrusion temperature window is too narrow.",
                "cause_machine": "Legacy extruders require screw redesign for bio-polymers.",
                "cause_manpower": "Workers safety during high-temperature handling.",
                "cause_measurement": "Testing migration kinetics in fat-simulants.",
                "cause_mother_nature": "Persistent presence of phthalates in soil biosolid.",
                "primary_root_cause": "High migration rate of current bio-alternatives compared to DEHP.",
                "triz_contradiction": "Flexibility vs Migration Resistance"
            }
        return [json.dumps(resp)]

def run_mock_pipeline():
    print("=== ITHA Mock Pipeline Running ===")
    dspy.settings.configure(lm=DummyLM())
    analyst = IshikawaAnalyst()
    
    with open(CASE_STUDIES_JSON, 'r') as f:
        cases = json.load(f)
        
    for case in cases:
        csv_path = Path(__file__).parent.parent / "input" / "compounds" / case['compounds_file']
        df = pd.read_csv(csv_path)
        
        # Take just 2 for the mock to speed up
        for idx, row in df.head(2).iterrows():
            compound_name = row['name']
            print(f"  - Analyzing (Mock): {compound_name}")
            
            res = analyst(
                compound_name=compound_name,
                compound_type=case['id'],
                problem_statement=case['problem_statement']
            )
            
            # Save JSON
            report_data = {k: getattr(res, k) for k in res.keys()}
            report_data["compound_name"] = compound_name
            report_data["compound_type"] = case['id']
            
            report_path = REPORTS_DIR / f"{compound_name.replace(' ', '_')}_ishikawa.json"
            with open(report_path, 'w') as rf:
                json.dump(report_data, rf, indent=4)
            
            # Generate Diagram
            fig_path = FIGURES_DIR / f"{compound_name.replace(' ', '_')}_fishbone.png"
            generate_fishbone_diagram(res, compound_name, fig_path)

    print("=== Mock pipeline complete! ===")

if __name__ == "__main__":
    run_mock_pipeline()
