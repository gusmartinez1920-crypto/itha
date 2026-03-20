import sys
import os
from pathlib import Path
import dspy

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from dspy_setup import setup_dspy

def test_ollama_connection():
    print("=== Testing Ollama Connection with DSPy ===")
    lm = setup_dspy()
    
    if lm is None:
        print("[FAIL] setup_dspy() returned None.")
        return False
        
    try:
        # Simple test query
        res = lm("Say 'ITHA connection successful' if you can read this.", max_tokens=20)
        print(f"Response from Ollama: {res}")
        if "ITHA connection successful" in str(res):
            print("[SUCCESS] Ollama is responding correctly.")
            return True
        else:
            print("[WARN] Ollama responded, but unexpected output.")
            return True
    except Exception as e:
        print(f"[FAIL] Error communicating with Ollama: {e}")
        return False

if __name__ == "__main__":
    success = test_ollama_connection()
    sys.exit(0 if success else 1)
