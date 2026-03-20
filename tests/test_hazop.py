import sys
import os
from pathlib import Path
import dspy
import json

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from dspy_setup import setup_dspy
from modules.hazop_module import HazopAnalyst

def test_hazop():
    print("=== Testing HazopAnalyst with Ollama ===")
    setup_dspy()
    
    analyst = HazopAnalyst()
    
    compound_name = "DEHP (Di-2-ethylhexyl phthalate)"
    innovation_strategy = "Phase-separation of toxic components using segmented, biodegradable polyester chains to maintain flexibility without leaching."
    process_node = "Mixing Vessel V-101"
    guide_word = "MORE"
    parameter = "Temperature"
    
    print(f"Analyzing HAZOP Scenario: {guide_word} {parameter} at {process_node}")
    
    try:
        res = analyst.forward(
            compound_name=compound_name,
            innovation_strategy=innovation_strategy,
            process_node=process_node,
            guide_word=guide_word,
            parameter=parameter
        )
        
        print(f"\nDeviation Scenario: {res.deviation_scenario}")
        print(f"Potential Consequences: {res.potential_consequences}")
        print(f"Recommended Safeguards: {res.recommended_safeguards}")
        
        assert len(res.deviation_scenario) > 0
        assert len(res.potential_consequences) > 0
        print("\n[SUCCESS] HAZOP analysis completed successfully.")
        return True
    except Exception as e:
        print(f"\n[FAIL] Error during HAZOP analysis: {e}")
        return False

if __name__ == "__main__":
    success = test_hazop()
    sys.exit(0 if success else 1)
