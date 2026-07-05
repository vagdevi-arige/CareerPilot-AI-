import os
import yaml
from google.adk import Agent
from config.settings import settings
from tools.learning_tools import get_learning_resources

def create_roadmap_generator_agent(api_key: str = None) -> Agent:
    """
    Creates and returns the Roadmap Planner Agent.
    """
    prompt_path = os.path.join(settings.PROMPTS_DIR, "roadmap_generator.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        instruction = f.read()

    config_path = os.path.join(settings.BASE_DIR, "config", "agents_config.yaml")
    model_name = settings.DEFAULT_MODEL
    
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
            if "roadmap_generator" in config:
                agent_cfg = config["roadmap_generator"]
                model_name = agent_cfg.get("model", model_name)

    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
        os.environ["GOOGLE_API_KEY"] = api_key

    return Agent(
        name="roadmap_generator",
        model=model_name,
        instruction=instruction,
        tools=[get_learning_resources],
    )
