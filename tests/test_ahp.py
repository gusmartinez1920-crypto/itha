import sys
import os
from pathlib import Path
import dspy
import json

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from dspy_setup import setup_dspy
from modules.ahp_module import AhpDecisionMaker

def test_ahp():
    print("=== Testing AhpDecisionMaker with Ollama ===")
    setup_dspy()
    
    maker = AhpDecisionMaker()
    
    compound_name = "DEHP (Di-2-ethylhexyl phthalate)"
    ishikawa_report = "Root cause: Lack of cost-effective bio-based alternatives with equivalent performance in PVC matrices. Barriers include legacy machinery and purity requirements."
    triz_report = "Innovation: Segmented biodegradable polyester chains. Principles used: Segmentation, Taking Out, Local Quality. Resolution: Maintains flexibility while eliminating endocrine disruption via rapid metabolic cleavage."
    hazop_report = "Risks: Thermal degradation during mixing node V-101. Safeguards: Real-time temperature monitoring and jacketed cooling."
    
    print(f"Synthesizing Decision for: {compound_name}")
    
    try:
        res = maker.forward(
            compound_name=compound_name,
            ishikawa_report=ishikawa_report,
            triz_report=triz_report,
            hazop_report=hazop_report
        )
        
        print(f"\nScores:")
        print(f"  - Sustainability: {res.score_sustainability}")
        print(f"  - Feasibility: {res.score_feasibility}")
        print(f"  - Safety: {res.score_safety}")
        print(f"\nFinal Recommendation: {res.final_recommendation}")
        print(f"Justification: {res.justification_summary}")
        
        # Note: res.score_sustainability might be a string or float depending on LLM output
        # DSPy usually tries to cast if specified in Signature, but let's be safe.
        assert res.score_sustainability is not None
        print("\n[SUCCESS] AHP synthesis completed successfully.")
        return True
    except Exception as e:
        print(f"\n[FAIL] Error during AHP synthesis: {e}")
        return False

if __name__ == "__main__":
    success = test_ahp()
    sys.exit(0 if success else 1)
