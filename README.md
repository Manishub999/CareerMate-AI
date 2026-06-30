# AI CareerMate - Premium Placement Prep Assistant

AI CareerMate is a production-grade, portfolio-quality campus placement assistant powered by the Google Agent Development Kit (ADK) and Gemini models. It helps students prepare for placement tests and interviews across 7 major IT and analytical career tracks.

The system integrates custom Python analytical engines, a local Model Context Protocol (MCP) server, and a filesystem-based Agent Skill loaded with syllabus manuals, mock portfolios, and interview guidebooks.

---

## 🌟 Key Features

1. **Detailed Resume & ATS Analyzer:**
   - Evaluates resume text against a target track.
   - Calculates a compatibility score out of 100 with a detailed breakdown (Section coverage, Contact details, Keyword density, Formatting).
   - Recommends role-specific certifications (e.g. CCNA, ISTQB) and premium projects to build.
2. **Multi-Tier Skill Gap Analyzer:**
   - Identifies missing skills and groups them into **Beginner**, **Intermediate**, and **Advanced** tiers.
   - Assigns priority weights (**High**, **Medium**, **Low**) and supplies direct resource/study links.
3. **Flexible Study Roadmaps:**
   - Generates personalized study schedules of **8**, **12**, or **16** weeks.
   - Includes daily study targets, mini-project milestones, practice platforms, revision blocks, and mock interview checklists.
4. **Targeted Interview Question Generator:**
   - Focuses strictly on role-specific technical questions (Java collections, Python FastAPI, Full Stack React, QA automation locators, IT Support network diagnostics).
   - Generates behavioral HR questions (STAR method) at the end, and optional aptitude questions (Quant/Logical/Verbal) on demand.
   - Every question includes expected answers, difficulty levels (Easy/Medium/Hard), and interview tips.
5. **Company-Wise Placement Guide:**
   - Integrates hiring processes, rounds, packages, and preparation tips for **12 top employers**: TCS, Infosys, Wipro, Accenture, Deloitte, Capgemini, Cognizant, IBM, Oracle, Amazon, Microsoft, and Google.
6. **Robust MCP Integration:**
   - Dynamically exposes company profiles, hiring trends, statistics, aptitude practice tests, interview patterns, and salary insights via Stdio transport.

---

## 💼 Supported Placements Tracks
- **Data Analyst**
- **Software Developer**
- **Java Developer**
- **Python Developer**
- **Full Stack Developer**
- **QA/Test Engineer**
- **IT Support Engineer**

---

## 📂 Project Structure

```text
d:\CareerMate-AI/
  ├── .env                                  # API Keys and system configurations
  ├── requirements.txt                      # Project package dependencies
  ├── README.md                             # Project documentation (this file)
  ├── main.py                               # CLI console chatbot entry point
  └── careermate/
        ├── __init__.py                     # Package marker (empty to prevent side-effect imports)
        ├── agent.py                        # Root Agent and toolset connections
        ├── tools/                          # Core python tools registered with ADK
        │     ├── __init__.py
        │     ├── resume_analyzer.py        # ATS parsing, scoring, and cert mappings
        │     ├── gap_analyzer.py           # Skill gap tiering and study link mapping
        │     ├── roadmap_generator.py      # Weekly study plan builder (8/12/16 weeks)
        │     └── interview_generator.py    # Tech, HR, and Aptitude question builder
        ├── mcp/
        │     ├── __init__.py
        │     └── placement_mcp.py          # Custom stdio MCP server for recruitment stats
        └── skills/
              └── careermate-skill/         # Filesystem-loaded ADK Agent Skill
                    ├── SKILL.md            # Declarative career advisor instructions
                    ├── references/         # Syllabi, Aptitude, HR and Company guidebooks
                    │     ├── syllabus_data_analyst.md
                    │     ├── syllabus_software_developer.md
                    │     ├── syllabus_java_developer.md
                    │     ├── syllabus_python_developer.md
                    │     ├── syllabus_full_stack_developer.md
                    │     ├── syllabus_qa_engineer.md
                    │     ├── syllabus_it_support.md
                    │     ├── aptitude_guide.md
                    │     ├── hr_guide.md
                    │     └── company_prep_guide.md # Hiring guides for 12 companies
                    └── assets/
                          └── mock_profiles.json # Calibration profiles for 7 roles
```

---

## ⚙️ Architecture & Data Workflow

```mermaid
graph TD
    User([User CLI / UI]) -->|1. User Prompt| Runner[InMemoryRunner]
    Runner -->|2. Event Invocation| Agent[ADK LlmAgent]
    Agent -->|3. Read Instructions| Skill[Agent Skill: SKILL.md]
    Skill -.->|4. Load References| Ref[Syllabi, HR & Company Guides]
    Agent -->|5. Run Tool| PythonTools[Python Tools: Analyzer/Roadmaps]
    Agent -->|6. Query MCP| McpToolset[McpToolset]
    McpToolset -->|7. JSON-RPC over Stdio| FastMCP[FastMCP Server]
    FastMCP -->|8. Database Lookup| Insights[Company Stats, Aptitude Drills]
    Insights -->|9. Tool Response| Agent
    Agent -->|10. Final Natural Language Output| Runner
    Runner -->|11. Extracted Text Output| User
```

### ADK & MCP Event Cycles
- **ADK Event Loop:** When a user queries CareerMate, the ADK `Runner` constructs an `InvocationContext` and routes events to the `Agent`. The agent executes tools in a yield-pause-resume loop, applying state updates dynamically before producing the final response.
- **MCP Stdio Protocol:** The `McpToolset` runs a python subprocess using `sys.executable` pointing to `careermate.mcp.placement_mcp`. Communication is conducted via standard Input/Output streams using the JSON-RPC Model Context Protocol, ensuring process isolation and security.

---

## 🛠️ Installation & Setup

### 1. Initialize Virtual Environment
```bash
# Create venv
python -m venv .venv

# Activate (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Activate (macOS/Linux)
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Add API Keys
Create a `.env` file at the root of the workspace directory:
```env
GOOGLE_API_KEY="your_actual_gemini_api_key"
```

---

## 🚀 Usage & Execution

### 1. Interactive CLI Console
Launch the stylized chatbot interface:
```bash
python main.py
```

### 2. ADK Developer Web UI
To test CareerMate inside the web developer interface, execute `adk web` from the **parent directory** of `CareerMate-AI` to enable package auto-discovery:
```bash
# From workspace parent directory
adk web --port 8000
```
Open `http://localhost:8000` in your browser.

---

## 📊 Screenshots Placeholders

### Interactive Chat Console Welcome Screen
![Console Welcome Screenshot](file:///d:/CareerMate-AI/assets/console_welcome.png)
*(Placeholder: Run main.py to see the ASCII title art and color-highlighted feature selection)*

### ATS Resume Score Output
![ATS Score Output Screenshot](file:///d:/CareerMate-AI/assets/ats_score_output.png)
*(Placeholder: Run resume analysis to view the 100-point breakdown table and certification recommendations)*

---

## 🛠️ Tool Descriptions

| Tool Name | Type | Description |
| :--- | :--- | :--- |
| `analyze_resume` | Python Tool | Calculates ATS score, reviews formatting, and suggests certification/project tracks. |
| `analyze_skill_gaps` | Python Tool | Groups missing skills into Beginner/Intermediate/Advanced tiers with direct study links. |
| `generate_roadmap` | Python Tool | Generates personalized study schedules of 8, 12, or 16 weeks with daily hours. |
| `generate_interview_questions` | Python Tool | Priority-renders technical questions with answer hints and tips, followed by HR behavioral questions. |
| `get_company_profiles` | MCP Tool | Detailed recruitment profiles and rounds for 12 major employers (TCS to Google). |
| `get_hiring_trends` | MCP Tool | Volume indices, hiring windows, and forecasts for target roles. |
| `get_placement_statistics` | MCP Tool | Average packages, highest packages, top hirers, and selection ratios. |
| `get_aptitude_practice` | MCP Tool | Dynamic quantitative, logical, and verbal practice mock exams. |
| `get_interview_patterns` | MCP Tool | Statistical breakdown of assessment stages (coding vs system design vs HR ratios). |
| `get_salary_insights` | MCP Tool | Compensation ranges for entry-level, mid-level, and senior-level developers. |

---

## 🔮 Future Improvements & Web Migration
CareerMate-AI is built on a **frontend-agnostic MVC architecture**. All Python tools and MCP resources return structured dict/JSON objects that contain no CLI/print statements. This clean separation of concerns makes it future-ready:
- **Streamlit Frontend:** You can wrap CareerMate in a Streamlit page by directly importing `app` and invoking the tools asynchronously with `InMemoryRunner`.
- **React/Next.js Web Portal:** You can expose the ADK agent as a JSON REST API by executing `adk api_server` and building a React client that queries the REST endpoints.
- **Enhanced Database integration:** Connect candidate portfolios to live SQLite databases to save history across sessions.
