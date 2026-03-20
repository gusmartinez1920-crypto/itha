import dspy
from signatures.ahp_signature import AhpSignature

class AhpDecisionMaker(dspy.Module):
    """
    DSPy Module for AHP evaluation in ITHA.
    """
    def __init__(self):
        super().__init__()
        self.evaluator = dspy.ChainOfThought(AhpSignature)

    def forward(self, compound_name, ishikawa_report, triz_report, hazop_report):
        return self.evaluator(
            compound_name=compound_name,
            ishikawa_report=ishikawa_report,
            triz_report=triz_report,
            hazop_report=hazop_report
        )
