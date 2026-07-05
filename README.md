# CareerPilot AI 🚀

CareerPilot AI is an advanced, code-first AI-powered career accelerator and academic mentor designed for students targetting technology internships. It is built on Google's **Agent Development Kit (ADK)** and leverages Gemini 2.5 Flash to orchestrate a team of specialized sub-agents.

---

## Key Features

1.  **Resume Critique Hub 📄**: Extracts technical skills and executes a detailed gap analysis based on target career roles using standard PDF parsers.
2.  **Personalized Roadmap Planner 🗺️**: Synthesizes profile summaries and constructs custom week-by-week study plans using curated resource directories.
3.  **DSA Prep & Tutoring 💻**: Interactive code coaching including static AST syntax analysis and Big O complexity estimation.
4.  **Mock Interview Coach 🎙️**: Simulates interactive mock interviews, asks behavioral/technical questions sequentially, and saves structured feedback to local logs.
5.  **Curated Internship Matches 💼**: Recommends active internships matching specific skills and location preferences.
6.  **Unified Career Accelerator Pipeline 🚀**: Executes the full sequence of agents (Resume -> Roadmap -> Internship Recommendations) in a single workflow using shared session context.

---

## Architecture Design

CareerPilot AI uses a **Multi-Agent Orchestrator** pattern. Instead of using a single generalist model, the application coordinates five specialized agents:

```
                  ┌──────────────────────────────┐
                  │       Streamlit Web UI       │
                  └──────────────┬───────────────┘
                                 │
                                 ▼
                  ┌──────────────────────────────┐
                  │  CareerPilot Orchestrator    │
                  └──────────────┬───────────────┘
                                 │
         ┌───────────────┬───────┼───────────────┬───────────────┐
         ▼               ▼       ▼               ▼               ▼
   ┌───────────┐   ┌───────────┐┌───────────┐   ┌───────────┐   ┌───────────┐
   │  Resume   │   │  Roadmap  ││    DSA    │   │ Interview │   │Internship │
   │  Analyzer │   │  Planner  ││   Tutor   │   │   Coach   │   │ Recomm.   │
   └─────┬─────┘   └─────┬─────┘└─────┬─────┘   └─────┬─────┘   └─────┬─────┘
         │               │            │               │               │
         ▼               ▼            ▼               ▼               ▼
     [pypdf]         [Resource      [AST            [Log          [Listing
     Parser]         Registry]     Parser]         Writer]       Database]
```

*   **Google ADK Agent**: Defines instruction sets (system prompts), tools, and model choices.
*   **Google ADK InMemoryRunner**: Manages session state and conversation memory locally.
*   **Context Primitives**: Carries shared data and history across agents.
*   **Python Function Calling (Tools)**: Custom Python functions exposed directly to Gemini for deterministic evaluations.

---

## Folder Structure

```
careerpilot_ai/
│
├── config/                 # Agent parameters and environment setup
│   ├── settings.py         # Loads environment keys (GEMINI_API_KEY)
│   └── agents_config.yaml  # Temperature and model choices per agent
│
├── prompts/                # Externalized markdown system prompts
│   ├── resume_analyzer.txt
│   ├── roadmap_generator.txt
│   ├── dsa_prep.txt
│   ├── interview_prep.txt
│   └── internship_recommender.txt
│
├── tools/                  # Python functions declared as LLM tools
│   ├── resume_tools.py     # PDF text extraction
│   ├── learning_tools.py   # Curriculum search directories
│   ├── coding_tools.py     # Python code AST syntax checker
│   └── job_search_tools.py # Curated internship matching logic
│
├── agents/                 # Instantiates ADK agents with tools and prompts
│   ├── resume_analyzer.py
│   ├── roadmap_gen.py
│   ├── dsa_prep.py
│   ├── interview_prep.py
│   └── internship_rec.py
│
├── workflows/              # Orchestration workflows
│   └── career_flow.py      # Combines sub-agents and manages state
│
├── logs/                   # Stores local log exports (interview feedback)
├── main.py                 # Streamlit UI dashboard
├── requirements.txt        # Package requirements
└── .env.template           # Environment variables blueprint
```

---

## Installation & Setup

1.  **Clone the Repository**:
    ```bash
    git clone <repository_url>
    cd CapstoneProject
    ```

2.  **Activate Virtual Environment**:
    ```bash
    .venv\Scripts\activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure API Keys**:
    Create a `.env` file based on `.env.template`:
    ```bash
    copy .env.template .env
    ```
    Add your Gemini API Key in the `.env` file:
    ```env
    GEMINI_API_KEY=AIzaSy...
    ```

---

## How to Run & Demo

Start the local Streamlit server:
```bash
streamlit run main.py
```
This will spin up the dashboard on `http://localhost:8501`. You can then:
*   Add your Gemini API key directly in the sidebar if not set in `.env`.
*   Explore each specialized Hub or run the **🚀 End-to-End Career Accelerator** pipeline with a mock resume.
