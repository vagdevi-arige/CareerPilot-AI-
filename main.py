import os
import asyncio
import tempfile
import streamlit as st
from config.settings import settings
from workflows.career_flow import CareerPilotOrchestrator, QuotaExhaustedError, APIConfigurationError

# Set page config
st.set_page_config(
    page_title="CareerPilot AI - Advanced Career Accelerator",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Design
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');

/* Apply custom font */
html, body, [class*="css"], .stMarkdown {
    font-family: 'Outfit', sans-serif !important;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background-color: #0F121C;
    border-right: 1px solid rgba(255, 255, 255, 0.05);
}

/* Custom cards */
.glass-card {
    background: rgba(255, 255, 255, 0.02);
    backdrop-filter: blur(12px);
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.05);
    padding: 25px;
    margin-bottom: 20px;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
}

.job-card {
    background: rgba(142, 45, 226, 0.03);
    border-left: 4px solid #8E2DE2;
    border-radius: 4px 12px 12px 4px;
    padding: 15px 20px;
    margin-bottom: 15px;
    border-top: 1px solid rgba(255, 255, 255, 0.03);
    border-right: 1px solid rgba(255, 255, 255, 0.03);
    border-bottom: 1px solid rgba(255, 255, 255, 0.03);
}

/* Gradient headings */
.gradient-header {
    background: linear-gradient(45deg, #8E2DE2, #4A00E0);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

.gradient-teal {
    background: linear-gradient(45deg, #00C6FF, #0072FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

/* Button styling */
.stButton>button {
    background: linear-gradient(45deg, #4A00E0, #8E2DE2) !important;
    color: white !important;
    border: none !important;
    padding: 12px 28px !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    box-shadow: 0 4px 15px rgba(142, 45, 226, 0.3) !important;
    transition: all 0.3s ease !important;
    width: 100%;
}

.stButton>button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(142, 45, 226, 0.5) !important;
    color: white !important;
}

</style>
""", unsafe_allow_html=True)

# Helper function to run agent methods safely catching quota limits and API issues
def run_agent_safely(coro):
    try:
        return asyncio.run(coro)
    except QuotaExhaustedError as eq:
        st.error(str(eq))
        return None
    except APIConfigurationError as ea:
        st.error(str(ea))
        return None
    except Exception as e:
        st.error(f"⚠️ {str(e)}")
        return None

# Initialize Session State
if "api_key" not in st.session_state:
    st.session_state.api_key = settings.GEMINI_API_KEY

if "orchestrator" not in st.session_state or st.session_state.get("api_key_updated", False):
    if st.session_state.api_key:
        st.session_state.orchestrator = CareerPilotOrchestrator(api_key=st.session_state.api_key)
        st.session_state.api_key_updated = False
    else:
        st.session_state.orchestrator = None

# Chat history initialization
if "dsa_chat" not in st.session_state:
    st.session_state.dsa_chat = []

if "interview_chat" not in st.session_state:
    st.session_state.interview_chat = []

# Sidebar Navigation
with st.sidebar:
    st.markdown('<h1 class="gradient-header" style="font-size: 2.2rem; margin-bottom: 0;">🚀 CareerPilot</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: #888; font-size: 0.9rem; margin-top: 0;">ADK-based Career Accelerator</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # API Key Input
    user_api_key = st.text_input(
        "Gemini API Key",
        value=st.session_state.api_key,
        type="password",
        help="Paste your Gemini API key here. If set in .env, it loads automatically."
    )
    if user_api_key != st.session_state.api_key:
        st.session_state.api_key = user_api_key
        st.session_state.api_key_updated = True
        st.rerun()
        
    st.markdown("---")
    
    # Mode selector
    mode = st.radio(
        "Select Feature Hub",
        options=[
            "🚀 Career Pilot Pipeline",
            "📄 Resume Critique",
            "🗺️ Learning Roadmap",
            "💻 DSA Preparation",
            "🎙️ Mock Interview",
            "💼 Internship Listings"
        ]
    )
    
    st.markdown("---")
    st.markdown("### Powered by Google ADK")
    st.markdown("[Google ADK Python Framework](https://github.com/google/adk-python)")

# Main Display
if not st.session_state.api_key:
    st.warning("⚠️ Please provide your **Gemini API Key** in the sidebar to start using CareerPilot AI.")
    st.info("💡 You can get a free API key from Google AI Studio.")
    st.stop()

# Helper to verify orchestrator
if not st.session_state.orchestrator:
    st.session_state.orchestrator = CareerPilotOrchestrator(api_key=st.session_state.api_key)

# -----------------
# 1. Full Pipeline Hub (Consolidated Call)
# -----------------
if mode == "🚀 Career Pilot Pipeline":
    st.markdown('<h1 class="gradient-header" style="font-size: 2.5rem; margin-bottom: 10px;">🚀 End-to-End Career Accelerator</h1>', unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.1rem; color:#bbb;'>Upload your resume, set your target role, and let our Lead Coordinator Agent build your entire plan (critique, roadmap, and internships) in a **single consolidated Gemini API call**.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("Candidate Information")
        resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
        target_role = st.text_input("Target Role", placeholder="e.g. Frontend Engineer, Machine Learning Engineer")
        preferred_loc = st.text_input("Preferred Location", placeholder="e.g. Remote, Seattle, WA")
        
        run_pipeline = st.button("Analyze & Launch Career Plan")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        if run_pipeline:
            if not resume_file:
                st.error("Please upload a PDF resume first.")
            elif not target_role:
                st.error("Please enter a target role.")
            else:
                with st.spinner("Executing Google ADK Coordinator Agent (Single-Request)..."):
                    # Save PDF to temp file
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                        tmp_file.write(resume_file.read())
                        tmp_path = tmp_file.name
                    
                    try:
                        # Run full consolidated pipeline safely
                        results = run_agent_safely(
                            st.session_state.orchestrator.run_full_pipeline(
                                tmp_path, target_role, preferred_loc or "Any"
                            )
                        )
                        if results:
                            st.session_state.pipeline_results = results
                            st.success("Plan generated successfully in a single request!")
                    finally:
                        # Clean up temp file
                        if os.path.exists(tmp_path):
                            os.remove(tmp_path)
                            
        # Display Pipeline Results
        if "pipeline_results" in st.session_state:
            results = st.session_state.pipeline_results
            
            tab1, tab2, tab3, tab4 = st.tabs([
                "📄 Resume Analysis", 
                "🗺️ Learning Roadmap", 
                "💼 Suggested Internships",
                "📋 Full Coordinator Report"
            ])
            
            with tab1:
                st.markdown(results["resume_analysis"])
                
            with tab2:
                st.markdown(results["learning_roadmap"])
                
            with tab3:
                st.markdown(results["internship_recommendations"])
                
            with tab4:
                st.markdown(results.get("full_report", ""))
        else:
            st.info("ℹ️ Fill in the details on the left and click 'Analyze & Launch Career Plan' to run the agentic pipeline.")

# -----------------
# 2. Resume Critique Hub
# -----------------
elif mode == "📄 Resume Critique":
    st.markdown('<h1 class="gradient-teal" style="font-size: 2.5rem; margin-bottom: 10px;">📄 Resume Critique Hub</h1>', unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.1rem; color:#bbb;'>Upload your resume for a gap analysis tailored to your target job profile.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 3])
    
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"], key="single_resume")
        target_role = st.text_input("Target Role", placeholder="e.g. Backend Developer", key="single_role")
        analyze_btn = st.button("Run Resume Critique")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        if analyze_btn:
            if not resume_file:
                st.error("Please upload a PDF resume.")
            elif not target_role:
                st.error("Please specify a target role.")
            else:
                with st.spinner("Analyzing resume content..."):
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                        tmp_file.write(resume_file.read())
                        tmp_path = tmp_file.name
                    
                    try:
                        response = run_agent_safely(
                            st.session_state.orchestrator.run_resume_analysis(tmp_path, target_role)
                        )
                        if response:
                            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                            st.subheader("Analysis Feedback")
                            st.markdown(response)
                            st.markdown('</div>', unsafe_allow_html=True)
                    finally:
                        if os.path.exists(tmp_path):
                            os.remove(tmp_path)

# -----------------
# 3. Learning Roadmap Hub
# -----------------
elif mode == "🗺️ Learning Roadmap":
    st.markdown('<h1 class="gradient-header" style="font-size: 2.5rem; margin-bottom: 10px;">🗺️ Personalized Roadmap Hub</h1>', unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.1rem; color:#bbb;'>Bridge your skill gaps with a custom step-by-step learning path.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 3])
    
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        current_skills = st.text_area("Your Current Skills / Profile Summary", placeholder="e.g. Python, basic HTML, SQL. No framework experience.")
        target_role = st.text_input("Target Career Role", placeholder="e.g. Fullstack Developer")
        roadmap_btn = st.button("Generate Learning Roadmap")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        if roadmap_btn:
            if not current_skills or not target_role:
                st.error("Please provide both your current skills and target role.")
            else:
                with st.spinner("Building custom study roadmap..."):
                    response = run_agent_safely(
                        st.session_state.orchestrator.run_roadmap_generation(current_skills, target_role)
                    )
                    if response:
                        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                        st.subheader("Your Study Roadmap")
                        st.markdown(response)
                        st.markdown('</div>', unsafe_allow_html=True)

# -----------------
# 4. DSA Prep Hub
# -----------------
elif mode == "💻 DSA Preparation":
    st.markdown('<h1 class="gradient-teal" style="font-size: 2.5rem; margin-bottom: 10px;">💻 DSA Preparation Hub</h1>', unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.1rem; color:#bbb;'>Practice Data Structures and Algorithms with a personal tutor and analyze code complexity.</p>", unsafe_allow_html=True)
    
    tab_chat, tab_code = st.tabs(["💬 Tutor Chat", "🔍 Code Complexity Analyzer"])
    
    with tab_chat:
        # Display chat messages
        for msg in st.session_state.dsa_chat:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])
                
        user_input = st.chat_input("Ask about recursion, DP, graph algorithms, or seek code review...", key="dsa_input")
        
        if user_input:
            st.session_state.dsa_chat.append({"role": "user", "content": user_input})
            with st.chat_message("user"):
                st.write(user_input)
                
            with st.spinner("DSA Tutor is thinking..."):
                response = run_agent_safely(
                    st.session_state.orchestrator.run_dsa_session(user_input)
                )
                if response:
                    st.session_state.dsa_chat.append({"role": "assistant", "content": response})
                    with st.chat_message("assistant"):
                        st.markdown(response)
                    
    with tab_code:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("Submit Python Code for Complexity Analysis")
        code_input = st.text_area("Paste Python function here:", value="""def has_duplicates(nums):
    # Check for duplicates in a list
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False""", height=180)
        
        analyze_code_btn = st.button("Run Static Complexity Check")
        st.markdown('</div>', unsafe_allow_html=True)
        
        if analyze_code_btn:
            with st.spinner("Running AST analysis tool..."):
                prompt = f"Perform a syntax and Big O complexity check on this code:\n\n```python\n{code_input}\n```"
                response = run_agent_safely(
                    st.session_state.orchestrator.run_dsa_session(prompt)
                )
                if response:
                    st.markdown("### Code Evaluation & Feedback")
                    st.markdown(response)

# -----------------
# 5. Mock Interview Hub
# -----------------
elif mode == "🎙️ Mock Interview":
    st.markdown('<h1 class="gradient-header" style="font-size: 2.5rem; margin-bottom: 10px;">🎙️ Mock Interview Coach</h1>', unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.1rem; color:#bbb;'>Engage in an interactive mock interview. Answer technical and behavioral questions one by one, then save your session log.</p>", unsafe_allow_html=True)
    
    col_chat, col_controls = st.columns([3, 1])
    
    with col_chat:
        st.markdown("### Interview Session Chat")
        
        # Display session chat
        for msg in st.session_state.interview_chat:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])
                
        user_response = st.chat_input("Enter your response to the interviewer...", key="interview_input")
        
        if user_response:
            st.session_state.interview_chat.append({"role": "user", "content": user_response})
            with st.chat_message("user"):
                st.write(user_response)
                
            with st.spinner("Interviewer is listening..."):
                response = run_agent_safely(
                    st.session_state.orchestrator.run_mock_interview_session(user_response)
                )
                if response:
                    st.session_state.interview_chat.append({"role": "assistant", "content": response})
                    with st.chat_message("assistant"):
                        st.markdown(response)
                    
    with col_controls:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("Session Controls")
        st.write("Configure the session or finalize it to write files.")
        
        init_role = st.text_input("Interview Target Role", "Software Engineer")
        init_type = st.selectbox("Interview Type", ["Behavioral (STAR)", "Technical System Design", "Coding/Algorithm Conceptual"])
        
        start_btn = st.button("Initialize Interview Session")
        st.markdown("---")
        
        student_name = st.text_input("Your Name", "Student")
        score = st.slider("Self-Assessed Score (or Agent Final Score)", 1.0, 10.0, 7.5, step=0.5)
        summary = st.text_area("Feedback Summary (to log)", "Candidate showed good problem solving but needs work on structured coding approach.")
        
        save_btn = st.button("Log & Save Feedback")
        st.markdown('</div>', unsafe_allow_html=True)
        
        if start_btn:
            st.session_state.interview_chat = []
            prompt = f"Hi! I want to start a mock interview for the role of '{init_role}' specializing in '{init_type}'."
            with st.spinner("Initializing interviewer..."):
                response = run_agent_safely(
                    st.session_state.orchestrator.run_mock_interview_session(prompt)
                )
                if response:
                    st.session_state.interview_chat.append({"role": "assistant", "content": response})
                    st.rerun()
                    
        if save_btn:
            with st.spinner("Logging feedback details..."):
                prompt = (
                    f"Please log the session feedback report to the filesystem using the save_mock_session_feedback tool. "
                    f"Student Name: {student_name}, Role: {init_role}, Score: {score}, Summary: {summary}"
                )
                response = run_agent_safely(
                    st.session_state.orchestrator.run_mock_interview_session(prompt)
                )
                if response:
                    st.success("Feedback saved successfully! Check `./logs/interview_feedback.txt`.")
                    st.info(response)

# -----------------
# 6. Internship Matches Hub
# -----------------
elif mode == "💼 Internship Listings":
    st.markdown('<h1 class="gradient-teal" style="font-size: 2.5rem; margin-bottom: 10px;">💼 Curated Internship Finder</h1>', unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.1rem; color:#bbb;'>Search and discover listings matching your career aspirations.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        search_role = st.text_input("Position / Tech Skill", placeholder="e.g. React, ML, Python")
        search_loc = st.text_input("Preferred Location", value="Remote")
        search_btn = st.button("Search Internships")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        if search_btn:
            if not search_role:
                st.error("Please enter a tech skill or position keyword.")
            else:
                with st.spinner("Fetching matching positions..."):
                    response = run_agent_safely(
                        st.session_state.orchestrator.run_internship_recommendations(search_role, search_loc)
                    )
                    if response:
                        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                        st.subheader("Matching Listings")
                        st.markdown(response)
                        st.markdown('</div>', unsafe_allow_html=True)
