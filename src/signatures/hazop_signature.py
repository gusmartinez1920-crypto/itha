import dspy

class HazopSignature(dspy.Signature):
    """
    Expert in Hazard and Operability Study (HAZOP).
    Analyze potential process deviations for innovative chemical material substitutions.
    Identify risks and recommend safeguards for the proposed innovation strategy.
    """
    
    compound_name: str = dspy.InputField(desc="Chemical compound name")
    innovation_strategy: str = dspy.InputField(desc="The TRIZ-based solution proposed in Phase 2")
    process_node: str = dspy.InputField(desc="Industrial unit/node (e.g., Storage, Mixing, Extrusion)")
    guide_word: str = dspy.InputField(desc="HAZOP Guide word (e.g., MORE, LESS, NONE, REVERSE)")
    parameter: str = dspy.InputField(desc="Process parameter (e.g., Temperature, Pressure, Stability, Flow)")

    deviation_scenario: str = dspy.OutputField(desc="Description of the deviation (Guide word + Parameter)")
    potential_consequences: str = dspy.OutputField(desc="Impact on process safety, workers, or quality")
    recommended_safeguards: str = dspy.OutputField(desc="Suggested mitigations or engineering controls")
