import sys
import os
from pathlib import Path
import dspy
import json

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from dspy_setup import setup_dspy
from modules.triz_module import TrizExpert
from config import ROOT

def test_triz():
    print("=== Testing TrizExpert with Ollama ===")
    setup_dspy()
    
    principles_path = ROOT / "src" / "resources" / "triz_principles.json"
    expert = TrizExpert(principles_path)
    
    compound_name = "DEHP (Di-2-ethylhexyl phthalate)"
    compound_type = "plasticizer"
    technical_contradiction = "To improve environmental safety and biodegradability, the mechanical performance and cost-effectiveness must be maintained."
    
    print(f"Analyzing Contradiction: {technical_contradiction}")
    
    try:
        res = expert.forward(
            compound_name=compound_name,
            compound_type=compound_type,
            technical_contradiction=technical_contradiction
        )
        
        print(f"\nSelected Principles: {res.selected_principles}")
        print(f"Innovative Solutions: {res.innovative_solutions}")
        print(f"Resolution Summary: {res.resolution_summary}")
        
        assert len(res.selected_principles) > 0
        assert len(res.innovative_solutions) > 0
        print("\n[SUCCESS] TRIZ analysis completed successfully.")
        return True
    except Exception as e:
        print(f"\n[FAIL] Error during TRIZ analysis: {e}")
        return False

if __name__ == "__main__":
    success = test_triz()
    sys.exit(0 if success else 1)
