import dspy
import json
from pathlib import Path
from signatures.triz_signature import TrizSignature

class TrizExpert(dspy.Module):
    """
    DSPy Module that uses TRIZ principles to resolve technical contradictions.
    """
    def __init__(self, principles_path):
        super().__init__()
        self.reasoner = dspy.ChainOfThought(TrizSignature)
        with open(principles_path, 'r') as f:
            self.principles_data = json.load(f)
            self.principles_context = "\n".join([f"{k}. {v['name']}: {v['description']}" for k, v in self.principles_data.items()])

    def forward(self, compound_name, compound_type, technical_contradiction):
        return self.reasoner(
            compound_name=compound_name,
            compound_type=compound_type,
            technical_contradiction=technical_contradiction,
            triz_principles_context=self.principles_context
        )
