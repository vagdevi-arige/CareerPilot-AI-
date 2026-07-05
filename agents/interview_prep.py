import os
import yaml
from google.adk import Agent
from config.settings import settings

def save_mock_session_feedback(student_name: str, target_role: str, score: float, feedback_summary: str) -> str:
    """
    Saves the student's mock interview feedback report and score to the local logs.
    
    Args:
        student_name: The name of the student.
        target_role: The role they interviewed for (e.g. 'Software Engineer').
        score: The rating score given (1.0 to 10.0).
        feedback_summary: A concise summary of their strengths and areas of improvement.
        
    Returns:
        A confirmation message indicating the report has been successfully recorded.
    """
    try:
        log_dir = os.path.join(settings.BASE_DIR, "logs")
        os.makedirs(log_dir, exist_ok=True)
        
        file_path = os.path.join(log_dir, "interview_feedback.txt")
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(f"Student: {student_name}\n")
            f.write(f"Role: {target_role}\n")
            f.write(f"Score: {score}/10\n")
            f.write(f"Summary: {feedback_summary}\n")
            f.write("-" * 40 + "\n")
            
        return f"Feedback successfully logged to {file_path}"
    except Exception as e:
        return f"Failed to log feedback: {str(e)}"

def create_interview_prep_agent(api_key: str = None) -> Agent:
    """
    Creates and returns the Interview Coach Agent.
    """
    prompt_path = os.path.join(settings.PROMPTS_DIR, "interview_prep.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        instruction = f.read()

    config_path = os.path.join(settings.BASE_DIR, "config", "agents_config.yaml")
    model_name = settings.DEFAULT_MODEL
    
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
            if "interview_prep" in config:
                agent_cfg = config["interview_prep"]
                model_name = agent_cfg.get("model", model_name)

    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
        os.environ["GOOGLE_API_KEY"] = api_key

    return Agent(
        name="interview_prep",
        model=model_name,
        instruction=instruction,
        tools=[save_mock_session_feedback],
    )
