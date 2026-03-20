import sys
import os
import json
import pandas as pd

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import OUTPUT_DIR

def consolidate_itha_results():
    all_results = []
    
    cases = ["case_plasticizers", "case_preservatives"]
    
    for case in cases:
        case_dir = os.path.join(OUTPUT_DIR, case)
        if not os.path.exists(case_dir):
            print(f"[WARNING] Directory not found: {case_dir}")
            continue
            
        for filename in os.listdir(case_dir):
            if filename.endswith("_full.json"):
                filepath = os.path.join(case_dir, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    
                compound = data.get("compound", "Unknown")
                ahp = data.get("ahp", {})
                
                all_results.append({
                    "Compound": compound,
                    "Case Study": case.replace("case_", "").capitalize(),
                    "Sustainability": ahp.get("score_sustainability", 0),
                    "Feasibility": ahp.get("score_feasibility", 0),
                    "Safety": ahp.get("score_safety", 0),
                    "Overall Score": round((ahp.get("score_sustainability", 0) + 
                                          ahp.get("score_feasibility", 0) + 
                                          ahp.get("score_safety", 0)) / 3, 2),
                    "Recommendation": ahp.get("final_recommendation", "N/A")
                })
    
    if not all_results:
        print("[ERROR] No results found to consolidate.")
        return

    df = pd.DataFrame(all_results)
    
    # Sort by Overall Score descending
    df = df.sort_values(by="Overall Score", ascending=False)
    
    # Save CSV
    csv_path = os.path.join(OUTPUT_DIR, "consolidation_summary.csv")
    df.to_csv(csv_path, index=False)
    print(f"✅ Saved consolidated CSV: {csv_path}")
    
    # Generate Markdown Summary
    md_path = os.path.join(OUTPUT_DIR, "final_summary_report.md")
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write("# ITHA Framework: Large-Scale Analysis Final Summary\n\n")
        f.write(f"Total Compounds Analyzed: {len(df)}\n\n")
        
        f.write("## Top 10 Recommended Substitutions\n\n")
        f.write(df.head(10).to_markdown(index=False))
        f.write("\n\n")
        
        f.write("## Results by Case Study\n\n")
        for case in df["Case Study"].unique():
            f.write(f"### {case}\n\n")
            case_df = df[df["Case Study"] == case]
            f.write(case_df.to_markdown(index=False))
            f.write("\n\n")
            
    print(f"✅ Saved final summary report: {md_path}")

if __name__ == "__main__":
    consolidate_itha_results()
