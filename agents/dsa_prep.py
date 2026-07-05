import os
import yaml
from google.adk import Agent
from config.settings import settings
from tools.coding_tools import analyze_python_code

def create_dsa_prep_agent(api_key: str = None) -> Agent:
    """
    Creates and returns the DSA Prep Agent.
    """
    prompt_path = os.path.join(settings.PROMPTS_DIR, "dsa_prep.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        instruction = f.read()

    config_path = os.path.join(settings.BASE_DIR, "config", "agents_config.yaml")
    model_name = settings.DEFAULT_MODEL
    
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
            if "dsa_prep" in config:
                agent_cfg = config["dsa_prep"]
                model_name = agent_cfg.get("model", model_name)

    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
        os.environ["GOOGLE_API_KEY"] = api_key

    return Agent(
        name="dsa_prep",
        model=model_name,
        instruction=instruction,
        tools=[analyze_python_code],
    )
