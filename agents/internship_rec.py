import os
import yaml
from google.adk import Agent
from config.settings import settings
from tools.job_search_tools import search_internship_listings

def create_internship_recommender_agent(api_key: str = None) -> Agent:
    """
    Creates and returns the Internship Recommender Agent.
    """
    prompt_path = os.path.join(settings.PROMPTS_DIR, "internship_recommender.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        instruction = f.read()

    config_path = os.path.join(settings.BASE_DIR, "config", "agents_config.yaml")
    model_name = settings.DEFAULT_MODEL
    
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
            if "internship_recommender" in config:
                agent_cfg = config["internship_recommender"]
                model_name = agent_cfg.get("model", model_name)

    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
        os.environ["GOOGLE_API_KEY"] = api_key

    return Agent(
        name="internship_recommender",
        model=model_name,
        instruction=instruction,
        tools=[search_internship_listings],
    )
