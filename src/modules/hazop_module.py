import dspy
from signatures.hazop_signature import HazopSignature

class HazopAnalyst(dspy.Module):
    """
    DSPy Module for HAZOP risk assessment in ITHA.
    """
    def __init__(self):
        super().__init__()
        self.reasoner = dspy.ChainOfThought(HazopSignature)

    def forward(self, compound_name, innovation_strategy, process_node, guide_word, parameter):
        return self.reasoner(
            compound_name=compound_name,
            innovation_strategy=innovation_strategy,
            process_node=process_node,
            guide_word=guide_word,
            parameter=parameter
        )
