import asyncio
import re
from google.adk.runners import InMemoryRunner
from agents import (
    create_resume_analyzer_agent,
    create_roadmap_generator_agent,
    create_dsa_prep_agent,
    create_interview_prep_agent,
    create_internship_recommender_agent,
    create_coordinator_agent
)

class QuotaExhaustedError(Exception):
    """Exception raised when the Gemini API quota limit is reached (HTTP 429)."""
    pass

class APIConfigurationError(Exception):
    """Exception raised when the Gemini API Key is invalid or misconfigured."""
    pass

class CareerPilotOrchestrator:
    """
    Main orchestrator coordinating all specialized CareerPilot AI sub-agents.
    Optimized to reduce API calls by utilizing a consolidated CareerCoordinatorAgent.
    """
    def __init__(self, api_key: str = None):
        # Initialize sub-agents
        self.resume_agent = create_resume_analyzer_agent(api_key)
        self.roadmap_agent = create_roadmap_generator_agent(api_key)
        self.dsa_agent = create_dsa_prep_agent(api_key)
        self.interview_agent = create_interview_prep_agent(api_key)
        self.internship_agent = create_internship_recommender_agent(api_key)
        self.coordinator_agent = create_coordinator_agent(api_key)
        
        # Wrap each agent in an InMemoryRunner to preserve conversation sessions
        self.resume_runner = InMemoryRunner(agent=self.resume_agent)
        self.roadmap_runner = InMemoryRunner(agent=self.roadmap_agent)
        self.dsa_runner = InMemoryRunner(agent=self.dsa_agent)
        self.interview_runner = InMemoryRunner(agent=self.interview_agent)
        self.internship_runner = InMemoryRunner(agent=self.internship_agent)
        self.coordinator_runner = InMemoryRunner(agent=self.coordinator_agent)

    async def _execute_with_retry(self, runner: InMemoryRunner, prompt: str) -> str:
        """
        Helper method to run prompts, extract text from Events, and catch quota/API errors.
        """
        try:
            # run_debug returns a list[Event]
            events = await runner.run_debug(prompt)
            
            # Extract combined text responses from the list of Events
            text_parts = []
            for event in events:
                if event.content and event.content.parts:
                    for part in event.content.parts:
                        if part.text:
                            text_parts.append(part.text)
            
            combined_text = "".join(text_parts).strip()
            if not combined_text:
                combined_text = "The agent did not generate any text response."
            return combined_text
            
        except Exception as e:
            err_msg = str(e)
            # Detect 429 / ResourceExhausted errors
            if "429" in err_msg or "ResourceExhausted" in err_msg or "quota" in err_msg.lower():
                raise QuotaExhaustedError(
                    "⚠️ Gemini API Quota Limit Exceeded. Please wait a minute and retry, "
                    "or enter a different Gemini API Key in the sidebar."
                )
            # Detect API key errors (API_KEY_INVALID, unauthorized, etc.)
            elif "api key" in err_msg.lower() or "unauthorized" in err_msg.lower() or "invalid key" in err_msg.lower():
                raise APIConfigurationError(
                    "⚠️ Invalid Gemini API Key. Please double-check your API Key in the sidebar and make sure it has permissions for Gemini 2.5 Flash."
                )
            # Catch other general API errors
            raise Exception(f"Google ADK Execution Error: {err_msg}")

    async def run_resume_analysis(self, file_path: str, target_role: str) -> str:
        """
        Runs the Resume Analyzer agent to parse and critique the user's resume.
        """
        prompt = (
            f"Please analyze the resume located at '{file_path}'. "
            f"The student's target role is '{target_role}'."
        )
        return await self._execute_with_retry(self.resume_runner, prompt)

    async def run_roadmap_generation(self, profile_summary: str, target_role: str) -> str:
        """
        Generates a personalized learning roadmap based on student profile and target role.
        """
        prompt = (
            f"Here is my professional profile/skills summary: {profile_summary}. "
            f"My target role is '{target_role}'. "
            f"Generate a detailed, phase-by-phase learning roadmap."
        )
        return await self._execute_with_retry(self.roadmap_runner, prompt)

    async def run_dsa_session(self, user_message: str) -> str:
        """
        Interacts with the DSA Prep Tutor agent.
        """
        return await self._execute_with_retry(self.dsa_runner, user_message)

    async def run_mock_interview_session(self, user_message: str) -> str:
        """
        Interacts with the Mock Interview Coach agent.
        """
        return await self._execute_with_retry(self.interview_runner, user_message)

    async def run_internship_recommendations(self, skills: str, location: str) -> str:
        """
        Finds internship listings matching the student's skills and preferred location.
        """
        prompt = (
            f"Suggest target roles and search listings based on my skills: '{skills}' "
            f"and my preferred location: '{location}'."
        )
        return await self._execute_with_retry(self.internship_runner, prompt)

    async def run_full_pipeline(self, resume_file_path: str, target_role: str, location: str) -> dict:
        """
        Executes the entire career plan pipeline in a SINGLE API request by delegating
        to the consolidated Lead Career Coordinator Agent.
        """
        prompt = (
            f"Please run the complete Career Accelerator pipeline for the resume file at '{resume_file_path}'. "
            f"The target career role is '{target_role}', and the preferred location is '{location}'."
        )
        
        # Execute single combined call
        response = await self._execute_with_retry(self.coordinator_runner, prompt)
        
        # Robustly parse the single consolidated markdown report into sections
        resume_analysis = ""
        learning_roadmap = ""
        intern_rec = ""
        
        # Regex or split based on expected Markdown headers
        parts_resume = re.split(r'##\s*📄\s*Resume Analysis\s*&\s*ATS Critique', response, flags=re.IGNORECASE)
        if len(parts_resume) > 1:
            parts_roadmap = re.split(r'##\s*🗺️\s*Personalized Learning Roadmap', parts_resume[1], flags=re.IGNORECASE)
            resume_analysis = parts_roadmap[0].strip()
            if len(parts_roadmap) > 1:
                parts_intern = re.split(r'##\s*💼\s*Curated Internship Recommendations', parts_roadmap[1], flags=re.IGNORECASE)
                learning_roadmap = parts_intern[0].strip()
                if len(parts_intern) > 1:
                    intern_rec = parts_intern[1].strip()
                else:
                    intern_rec = parts_roadmap[1].strip()
            else:
                learning_roadmap = parts_resume[1].strip()
        else:
            # Fallback if headers don't match exactly
            resume_analysis = response
            learning_roadmap = "Refer to the Resume Analysis tab for the complete plan."
            intern_rec = "Refer to the Resume Analysis tab for the complete plan."
            
        return {
            "resume_analysis": resume_analysis,
            "learning_roadmap": learning_roadmap,
            "internship_recommendations": intern_rec,
            "full_report": response
        }
