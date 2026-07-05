import os
import yaml
from google.adk import Agent
from config.settings import settings
from tools.resume_tools import extract_text_from_pdf

def create_resume_analyzer_agent(api_key: str = None) -> Agent:
    """
    Creates and returns the Resume Analyzer Agent.
    """
    # Load prompt template
    prompt_path = os.path.join(settings.PROMPTS_DIR, "resume_analyzer.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        instruction = f.read()

    # Load configuration
    config_path = os.path.join(settings.BASE_DIR, "config", "agents_config.yaml")
    temperature = 0.2
    model_name = settings.DEFAULT_MODEL
    
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
            if "resume_analyzer" in config:
                agent_cfg = config["resume_analyzer"]
                temperature = agent_cfg.get("temperature", temperature)
                model_name = agent_cfg.get("model", model_name)

    # Initialize agent
    # If api_key is provided, we can pass it via config or environment
    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
        os.environ["GOOGLE_API_KEY"] = api_key

    return Agent(
        name="resume_analyzer",
        model=model_name,
        instruction=instruction,
        tools=[extract_text_from_pdf],
        # Note: in ADK, parameters like temperature can be configured in run configs 
        # or directly if supported by the model initialization.
    )
