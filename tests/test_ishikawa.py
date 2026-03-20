import sys
import os
from pathlib import Path
import dspy
import json

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from modules.ishikawa_module import IshikawaAnalyst

# Dummy LM for testing compatibility with modern DSPy (JsonAdapter)
class DummyLM(dspy.LM):
    def __init__(self, **kwargs):
        super().__init__("ollama/llama3", **kwargs)
        self.provider = "ollama"
    
    def __call__(self, prompt=None, messages=None, **kwargs):
        # The JsonAdapter expects the output to be a JSON string containing the fields
        mock_response = {
            "reasoning": "Analysis shows critical barriers in material properties.",
            "cause_material": "High purity requirements for bio-based esters.",
            "cause_method": "Legacy batch processing with high waste.",
            "cause_machine": "Reactor incompatibility with new viscocity.",
            "cause_manpower": "Technicians unfamiliar with bio-based chemistry.",
            "cause_measurement": "Analytical methods for trace impurities needed.",
            "cause_mother_nature": "Significant carbon footprint in current synthesis.",
            "primary_root_cause": "Lack of cost-effective bio-based alternatives with equivalent performance.",
            "triz_contradiction": "Improve sustainability vs Maintain current production cost"
        }
        return [json.dumps(mock_response)]

def test_ishikawa():
    print("Testing IshikawaAnalyst with DummyLM (JSON mode)...")
    dspy.settings.configure(lm=DummyLM())
    
    analyst = IshikawaAnalyst()
    res = analyst(
        compound_name="Phenoxyethanol",
        compound_type="preservative",
        problem_statement="High aquatic toxicity and skin sensitization"
    )
    
    print(f"Primary Root Cause: {res.primary_root_cause}")
    assert len(res.primary_root_cause) > 0
    print("Test Passed!")

if __name__ == "__main__":
    test_ishikawa()
