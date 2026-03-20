import matplotlib.pyplot as plt
import numpy as np

def generate_fishbone_diagram(result, compound_name, output_path):
    """
    Generates an Ishikawa (Fishbone) diagram using Matplotlib.
    
    result: DSPy Prediction object with 6M fields.
    compound_name: Name of the compound.
    output_path: Path to save the PNG file.
    """
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_xlim(-1, 11)
    ax.set_ylim(-5, 5)
    ax.axis('off')

    # Central Backbone
    ax.annotate("", xy=(10, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", lw=3))
    ax.text(10.2, 0, f"PROBLEM:\n{result.primary_root_cause[:50]}...", verticalalignment='center', fontweight='bold', bbox=dict(facecolor='red', alpha=0.3))
    ax.text(0, 0.5, f"Material: {compound_name}", verticalalignment='bottom', fontweight='bold')

    # Define 6M categories and their labels from result
    categories = [
        ("Material", result.cause_material, 1, 1),
        ("Method", result.cause_method, 4, 1),
        ("Machine", result.cause_machine, 7, 1),
        ("Manpower", result.cause_manpower, 1, -1),
        ("Measurement", result.cause_measurement, 4, -1),
        ("Mother Nature", result.cause_mother_nature, 7, -1),
    ]

    for label, text, x, direction in categories:
        # Branch line
        ax.annotate("", xy=(x+1, 0), xytext=(x, 3*direction), arrowprops=dict(arrowstyle="-", lw=2))
        ax.text(x, 3.2*direction, label, fontweight='bold', horizontalalignment='center', verticalalignment='top' if direction < 0 else 'bottom')
        
        # Text box for causes
        wrapped_text = "\n".join([text[i:i+40] for i in range(0, min(len(text), 120), 40)])
        ax.text(x-0.5, 1.5*direction, wrapped_text, fontsize=8, horizontalalignment='right' if direction > 0 else 'left', 
                bbox=dict(boxstyle="round,pad=0.3", fc="cyan", alpha=0.1))

    plt.title(f"Ishikawa Diagram - {compound_name}", fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    return output_path
