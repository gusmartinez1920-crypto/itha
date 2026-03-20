import sys
import os
from pathlib import Path
import json
import dspy

# Fix path to include src
sys.path.append(str(Path(__file__).parent.parent / "src"))

from modules.ahp_module import AhpDecisionMaker

# Mock LM for AHP
class AhpDummyLM(dspy.LM):
    def __init__(self, **kwargs):
        super().__init__("ollama/llama3", **kwargs)
        self.provider = "ollama"
    
    def __call__(self, prompt=None, messages=None, **kwargs):
        p_str = str(prompt).lower()
        
        # Plasticizers logic
        if "dehp" in p_str or "dbp" in p_str:
            resp = {
                "reasoning": "Phthalates have high regulatory pressure but bio-alternatives face migration issues.",
                "score_sustainability": 9.5, # Bio-alternatives are very sustainable
                "score_feasibility": 7.0,      # Feasible but requires nanocomposites
                "score_safety": 8.0,           # HAZOP shows manageable risks
                "final_recommendation": "HIGHLY RECOMMENDED (WITH NANO-REINFORCEMENT)",
                "justification_summary": "The transition to bio-based plasticizers is ecologically urgent and technically viable through the proposed TRIZ-based nanocomposite strategy."
            }
        # Preservatives logic
        else:
            resp = {
                "reasoning": "Parabens are being phased out; organic acids need pH control.",
                "score_sustainability": 9.0,
                "score_feasibility": 6.5,      # Microencapsulation is more complex
                "score_safety": 7.5,           # Storage stability is a concern
                "final_recommendation": "RECOMMENDED (REQUIRES PH-CONTROL)",
                "justification_summary": "Bio-preservatives offer a safe toxicological profile, provided that the microencapsulation handles the pH-dependency of antimicrobial efficacy."
            }
        return [json.dumps(resp)]

def run_mock_ahp_pipeline():
    print("=== ITHA Mock AHP Pipeline Running ===")
    dspy.settings.configure(lm=AhpDummyLM())
    
    decision_maker = AhpDecisionMaker()
    
    output_dir = Path(__file__).parent.parent / "output"
    ishikawa_dir = output_dir / "ishikawa" / "reports"
    ahp_reports_dir = output_dir / "ahp" / "reports"
    ahp_reports_dir.mkdir(parents=True, exist_ok=True)
    
    compounds = [f.name.replace("_ishikawa.json", "") for f in ishikawa_dir.glob("*.json")]
    
    for tag in compounds:
        print(f"  - Analyzing (Mock AHP): {tag}")
        
        res = decision_maker.forward(
            compound_name=tag,
            ishikawa_report="Mock Ishikawa Summary",
            triz_report="Mock TRIZ Summary",
            hazop_report="Mock HAZOP Summary"
        )
        
        weights = {"sustainability": 0.4, "feasibility": 0.3, "safety": 0.3}
        s_tox = float(res.score_sustainability)
        s_fea = float(res.score_feasibility)
        s_saf = float(res.score_safety)
        
        global_score = (s_tox * weights["sustainability"] + 
                        s_fea * weights["feasibility"] + 
                        s_saf * weights["safety"])
        
        ahp_report = {
            "compound_name": tag.replace('_', ' '),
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

    print("=== Mock AHP pipeline complete! ===")

if __name__ == "__main__":
    run_mock_ahp_pipeline()
