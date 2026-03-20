import dspy

class TrizSignature(dspy.Signature):
    """
    Expert in TRIZ (Theory of Inventive Problem Solving).
    Take a technical contradiction (where improving one parameter worsens another)
    and use the 40 Inventive Principles to propose innovative solutions for material substitution.
    """
    
    compound_name: str = dspy.InputField(desc="Chemical compound name")
    compound_type: str = dspy.InputField(desc="Role/category of the compound (e.g., plasticizer, preservative)")
    technical_contradiction: str = dspy.InputField(desc="The conflict identified (e.g., 'Efficiency vs Cost')")
    triz_principles_context: str = dspy.InputField(desc="Description of the 40 TRIZ Inventive Principles")

    selected_principles: str = dspy.OutputField(desc="Top 3 TRIZ principles selected to solve the contradiction (Name + Number)")
    innovative_solutions: str = dspy.OutputField(desc="Detailed engineering or chemical strategies based on the selected principles")
    resolution_summary: str = dspy.OutputField(desc="Short summary of how the innovation breaks the technical trade-off")
