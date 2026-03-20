import sys
import os
from pathlib import Path
import json
import dspy

# Fix path to include src
sys.path.append(str(Path(__file__).parent.parent / "src"))

from config import SRC_DIR
from modules.hazop_module import HazopAnalyst

# Deterministic Mock LM for HAZOP
class HazopDummyLM(dspy.LM):
    def __init__(self, **kwargs):
        super().__init__("ollama/llama3", **kwargs)
        self.provider = "ollama"
        self.counter = 0
    
    def __call__(self, prompt=None, messages=None, **kwargs):
        # We know the matrix has 3 items: TEMPERATURE, STABILITY, VISCOSITY
        idx = self.counter % 3
        self.counter += 1
        
        if idx == 0: # TEMPERATURE
            resp = {
                "reasoning": "High temperatures can cause thermal decomposition.",
                "deviation_scenario": "MORE TEMPERATURE during mixing/extrusion",
                "potential_consequences": "Thermal degradation of bio-based components; loss of structural integrity.",
                "recommended_safeguards": "Redundant thermocouple monitoring; thermal interlock; screw speed optimization."
            }
        elif idx == 1: # STABILITY
            resp = {
                "reasoning": "Low stability leads to degradation during storage.",
                "deviation_scenario": "LESS STABILITY during storage",
                "potential_consequences": "Premature biodegradation; microbial contamination; production of organic acids.",
                "recommended_safeguards": "Temperature-controlled storage (4°C); UV-protected packaging; shelf-life validation."
            }
        else: # VISCOSITY
            resp = {
                "reasoning": "High viscosity increases pressure in the lines.",
                "deviation_scenario": "MORE VISCOSITY during flow",
                "potential_consequences": "Pump cavitation; blockage in manifold; inconsistent wall thickness in parts.",
                "recommended_safeguards": "Real-time rheological monitoring; heated transport lines; filter mesh cleaning."
            }
        return [json.dumps(resp)]

def run_mock_hazop_pipeline():
    print("=== ITHA Mock HAZOP Pipeline Running ===")
    dspy.settings.configure(lm=HazopDummyLM())
    
    hazop_analyst = HazopAnalyst()
    
    triz_reports_dir = Path(__file__).parent.parent / "output" / "triz" / "reports"
    hazop_reports_dir = Path(__file__).parent.parent / "output" / "hazop" / "reports"
    
    if hazop_reports_dir.exists():
        for f in hazop_reports_dir.glob("*.json"):
            f.unlink()
    hazop_reports_dir.mkdir(parents=True, exist_ok=True)
    
    hazop_matrix = [
        ("MORE", "TEMPERATURE", "Extrusion/Mixing"),
        ("LESS", "STABILITY", "Storage/Shelf-life"),
        ("MORE", "VISCOSITY", "Flow/Transport")
    ]
    
    triz_reports = list(triz_reports_dir.glob("*.json"))
    
    for report_file in triz_reports:
        print(f"  - Analyzing (Mock HAZOP): {report_file.name}")
        with open(report_file, 'r') as f:
            triz_data = json.load(f)
            
        compound_name = triz_data.get("compound_name", "Unknown")
        strategy = triz_data.get("resolution_summary", "")
        
        results = []
        for guide, param, node in hazop_matrix:
            res = hazop_analyst.forward(
                compound_name=compound_name,
                innovation_strategy=strategy,
                process_node=node,
                guide_word=guide,
                parameter=param
            )
            results.append({
                "node": node,
                "guide_word": guide,
                "parameter": param,
                "deviation": res.deviation_scenario,
                "consequences": res.potential_consequences,
                "safeguards": res.recommended_safeguards
            })

        output_report = {
            "compound_name": compound_name,
            "compound_type": triz_data.get("compound_type", ""),
            "hazop_results": results
        }
        
        output_path = hazop_reports_dir / f"{compound_name.replace(' ', '_')}_hazop.json"
        with open(output_path, 'w') as out:
            json.dump(output_report, out, indent=4)

    print("=== Mock HAZOP pipeline complete! ===")

if __name__ == "__main__":
    run_mock_hazop_pipeline()
