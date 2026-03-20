import dspy

class AhpSignature(dspy.Signature):
    """
    Expert in Multi-Criteria Decision Analysis (MCDA) using Analytic Hierarchy Process (AHP).
    Synthesize findings from Root Cause Analysis (Ishikawa), Innovation Strategy (TRIZ), 
    and Process Safety (HAZOP) to rank chemical material substitution candidates.
    Provide scores from 0.0 to 10.0 for each criterion.
    """
    
    compound_name: str = dspy.InputField(desc="Chemical compound name")
    ishikawa_report: str = dspy.InputField(desc="Summary of root causes and barriers")
    triz_report: str = dspy.InputField(desc="Summary of innovation strategy and resolution")
    hazop_report: str = dspy.InputField(desc="Summary of operational risks and safeguards")

    score_sustainability: float = dspy.OutputField(desc="Environmental/Toxicological safety score (0.0 - 10.0)")
    score_feasibility: float = dspy.OutputField(desc="Technical feasibility of the innovation (0.0 - 10.0)")
    score_safety: float = dspy.OutputField(desc="Operational safety and risk control (0.0 - 10.0)")
    
    final_recommendation: str = dspy.OutputField(desc="Short final verdict (e.g., HIGHLY RECOMMENDED, RECOMMENDED WITH CAUTION, NOT RECOMMENDED)")
    justification_summary: str = dspy.OutputField(desc="Synthesis of the decision rationale")
