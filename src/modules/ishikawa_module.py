import dspy
from signatures.ishikawa_signature import IshikawaSignature

class IshikawaAnalyst(dspy.Module):
    """
    DSPy Module that performs full 6M Root Cause Analysis.
    """
    def __init__(self):
        super().__init__()
        self.reasoner = dspy.ChainOfThought(IshikawaSignature)

    def forward(self, compound_name, compound_type, problem_statement, chemical_context=""):
        return self.reasoner(
            compound_name=compound_name,
            compound_type=compound_type,
            problem_statement=problem_statement,
            chemical_context=chemical_context
        )
