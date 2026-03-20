import sys
import os
from pathlib import Path
import json
import dspy

# Fix path to include src
sys.path.append(str(Path(__file__).parent.parent / "src"))

from config import REPORTS_DIR, SRC_DIR
from modules.triz_module import TrizExpert

# Mock LM for TRIZ
class TrizDummyLM(dspy.LM):
    def __init__(self, **kwargs):
        super().__init__("ollama/llama3", **kwargs)
        self.provider = "ollama"
    
    def __call__(self, prompt=None, messages=None, **kwargs):
        is_preservative = "preservative" in str(prompt).lower() or "case_preservatives" in str(prompt).lower()
        
        if is_preservative:
            resp = {
                "reasoning": "To resolve Safety vs Antimicrobial Efficacy, we can use Principle 35 (Parameter Changes).",
                "selected_principles": "35. Parameter Changes, 15. Dynamics, 24. Intermediary",
                "innovative_solutions": "1. Change the physical state of the preservative system (Principle 35) by creating a pH-responsive microencapsulation. 2. Use Dynamics (Principle 15) to release the active only when triggered by microbial metabolic side-products.",
                "resolution_summary": "Encapsulation allows high safety during formulation while providing targeted efficacy only when needed."
            }
        else:
            resp = {
                "reasoning": "To resolve Flexibility vs Migration Resistance, we can use Principle 40 (Composite Materials).",
                "selected_principles": "40. Composite Materials, 31. Porous Materials, 1. Segmentation",
                "innovative_solutions": "1. Create a composite material (Principle 40) where the plasticizer is chemically bonded to a nano-filler to prevent migration. 2. Use Porous Materials (Principle 31) as a 'sponge' to hold the plasticizer in place.",
                "resolution_summary": "Nanocomposite structures lock the plasticizer in the polymer matrix without losing elastic properties."
            }
        return [json.dumps(resp)]

def run_mock_triz_pipeline():
    print("=== ITHA Mock TRIZ Pipeline Running ===")
    dspy.settings.configure(lm=TrizDummyLM())
    
    principles_path = SRC_DIR / "resources" / "triz_principles.json"
    triz_expert = TrizExpert(principles_path)
    
    triz_reports_dir = Path(__file__).parent.parent / "output" / "triz" / "reports"
    triz_reports_dir.mkdir(parents=True, exist_ok=True)
    
    ishikawa_reports = list(REPORTS_DIR.glob("*.json"))
    
    for report_file in ishikawa_reports:
        print(f"  - Analyzing (Mock TRIZ): {report_file.name}")
        with open(report_file, 'r') as f:
            data = json.load(f)
            
        compound_name = data.get("compound_name", "Unknown")
        contradiction = data.get("triz_contradiction", "")
        
        res = triz_expert.forward(
            compound_name=compound_name,
            compound_type=data.get("compound_type", ""),
            technical_contradiction=contradiction
        )
        
        triz_data = {
            "compound_name": compound_name,
            "compound_type": data.get("compound_type", ""),
            "technical_contradiction": contradiction,
            "selected_principles": res.selected_principles,
            "innovative_solutions": res.innovative_solutions,
            "resolution_summary": res.resolution_summary
        }
        
        output_path = triz_reports_dir / f"{compound_name.replace(' ', '_')}_triz.json"
        with open(output_path, 'w') as out:
            json.dump(triz_data, out, indent=4)

    print("=== Mock TRIZ pipeline complete! ===")

if __name__ == "__main__":
    run_mock_triz_pipeline()
