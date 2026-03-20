import dspy

class IshikawaSignature(dspy.Signature):
    """
    Expert in Root Cause Analysis using the Ishikawa (Fishbone) 6M framework.
    Analyze why a specific material substitution is difficult or why the current material 
    is problematic, covering the 6 categories: Material, Method, Machine, Manpower, 
    Measurement, and Mother Nature (Environment).
    """
    
    compound_name: str = dspy.InputField(desc="Chemical compound or material name")
    compound_type: str = dspy.InputField(desc="Type of material (e.g., plasticizer, preservative)")
    problem_statement: str = dspy.InputField(desc="The effect/problem to analyze (e.g., environmental toxicity)")
    chemical_context: str = dspy.InputField(desc="Chemical properties, molecular weight, or industrial usage context")

    cause_material: str = dspy.OutputField(desc="Root causes related to chemical properties, raw materials, or substance purity")
    cause_method: str = dspy.OutputField(desc="Root causes in the production process, workflow, or disposal methods")
    cause_machine: str = dspy.OutputField(desc="Root causes involving equipment compatibility, automation, or maintenance")
    cause_manpower: str = dspy.OutputField(desc="Root causes related to personnel training, safety awareness, or manual handling")
    cause_measurement: str = dspy.OutputField(desc="Root causes in quality control, testing methods, or data precision")
    cause_mother_nature: str = dspy.OutputField(desc="Root causes related to environmental impact, sustainability, or external conditions")
    
    primary_root_cause: str = dspy.OutputField(desc="Summarize the most critical root cause that blocks sustainable substitution")
    triz_contradiction: str = dspy.OutputField(desc="Define a technical contradiction for TRIZ analysis (e.g., 'To improve safety, cost must increase')")
