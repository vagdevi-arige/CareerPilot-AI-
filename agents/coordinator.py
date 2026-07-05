import os
import yaml
from google.adk import Agent
from config.settings import settings
from tools.resume_tools import extract_text_from_pdf
from tools.learning_tools import get_learning_resources
from tools.job_search_tools import search_internship_listings

def create_coordinator_agent(api_key: str = None) -> Agent:
    """
    Creates and returns the Lead Career Coordinator Agent, which combines
    resume analysis, roadmap generation, and internship search.
    """
    # Load combined coordinator instruction
    prompt_path = os.path.join(settings.PROMPTS_DIR, "coordinator.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        instruction = f.read()

    # Default settings
    model_name = settings.DEFAULT_MODEL
    
    # Check for config file overrides
    config_path = os.path.join(settings.BASE_DIR, "config", "agents_config.yaml")
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
            if "resume_analyzer" in config:  # reuse resume_analyzer's config or settings
                agent_cfg = config["resume_analyzer"]
                model_name = agent_cfg.get("model", model_name)

    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
        os.environ["GOOGLE_API_KEY"] = api_key

    return Agent(
        name="career_coordinator",
        model=model_name,
        instruction=instruction,
        tools=[
            extract_text_from_pdf,
            get_learning_resources,
            search_internship_listings
        ]
    )
