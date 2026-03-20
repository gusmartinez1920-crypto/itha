import dspy
import os
from pathlib import Path
from dotenv import load_dotenv
from config import ROOT, DEFAULT_LLM_MODEL

# Load .env from root
load_dotenv(ROOT / ".env")

def setup_dspy():
    model_name = os.environ.get("LLM_MODEL", DEFAULT_LLM_MODEL)
    api_base = os.environ.get("OLLAMA_API_BASE", "http://ollama:11434")
    
    try:
        print(f"[INFO] Initializing ITHA DSPy with: {model_name}")
        
        if model_name.startswith("ollama/"):
            lm = dspy.LM(model_name, api_base=api_base)
        elif "gemini" in model_name.lower():
            api_key = os.environ.get("GOOGLE_API_KEY")
            lm = dspy.LM("google/" + model_name, api_key=api_key)
        elif "claude" in model_name.lower() or "anthropic" in model_name.lower():
            api_key = os.environ.get("ANTHROPIC_API_KEY")
            lm = dspy.LM("anthropic/" + model_name, api_key=api_key)
        elif "gpt" in model_name.lower():
            api_key = os.environ.get("OPENAI_API_KEY")
            lm = dspy.LM("openai/" + model_name, api_key=api_key)
        else:
            lm = dspy.LM(model_name)
            
        dspy.settings.configure(lm=lm)
        return lm
    except Exception as e:
        print(f"[WARN] Failed to init {model_name}: {e}. Running in simulation mode.")
        return None

# Global LM setup
lm = setup_dspy()
