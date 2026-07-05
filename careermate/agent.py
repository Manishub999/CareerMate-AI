import os
import sys
import pathlib
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

# Import ADK core components
# pyrefly: ignore [missing-import]
from google.adk.agents.llm_agent import Agent
# pyrefly: ignore [missing-import]
from google.adk.apps import App
# pyrefly: ignore [missing-import]
from google.adk.skills import load_skill_from_dir
# pyrefly: ignore [missing-import]
from google.adk.tools import skill_toolset
# pyrefly: ignore [missing-import]
from google.adk.tools.mcp_tool import McpToolset
# pyrefly: ignore [missing-import]
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

# Import custom python tools
from careermate.tools.resume_analyzer import analyze_resume
from careermate.tools.gap_analyzer import analyze_skill_gaps
from careermate.tools.roadmap_generator import generate_roadmap
from careermate.tools.interview_generator import generate_interview_questions

# 1. Load the career guidance Agent Skill from the filesystem
current_dir = pathlib.Path(__file__).parent.resolve()
skill_dir = current_dir / "skills" / "careermate-skill"

try:
    cm_skill = load_skill_from_dir(skill_dir)
except Exception as e:
    # Fallback/logging if skill loading fails
    print(f"Warning: Failed to load skill from {skill_dir}: {e}", file=sys.stderr)
    cm_skill = None

# 2. Build the SkillToolset integrating the skill and Python callables
skills_list = [cm_skill] if cm_skill else []
cm_skill_toolset = skill_toolset.SkillToolset(
    skills=skills_list,
    additional_tools=[
        analyze_resume,
        analyze_skill_gaps,
        generate_roadmap,
        generate_interview_questions
    ]
)

# 3. Configure connection parameters for the local stdio MCP server
# We use sys.executable dynamically to ensure we call the active python runtime.
project_root = str(pathlib.Path(__file__).parent.parent.resolve())
subprocess_env = os.environ.copy()
subprocess_env["PYTHONPATH"] = project_root


print("Creating MCP Toolset...")

mcp_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command=sys.executable,
            args=[
                "-u",
                "-X",
                "dev",
                "-m",
                "careermate.mcp.placement_mcp"
            ],
            env=subprocess_env
        )
    )
)

print("MCP Toolset created.")

# 4. Declare the root_agent incorporating the toolsets
root_agent = Agent(
    model="gemini-2.5-flash",
    name="careermate_placement_advisor",
    description="An AI CareerMate advisor helping students prepare for 7 key campus placement roles.",
    instruction=(
        "You are the CareerMate Placement Advisor. Your goal is to guide students preparing for campus placements across "
        "7 key roles (Data Analyst, Software Developer, Java Developer, Python Developer, Full Stack Developer, QA/Test Engineer, IT Support Engineer).\n\n"
        "Leverage the tools and protocols inside 'careermate-skill' to analyze resumes, calculate ATS compatibility scores, detect skill gaps, "
        "build tailored learning roadmaps, and generate mock technical, HR, and aptitude interview questions.\n"
        "Use the 'placement-insights-mcp' tools to provide company-wise statistics, interview formats, and aptitude drills."
    ),
    tools=[
        cm_skill_toolset,
        mcp_toolset,
        analyze_resume,
        analyze_skill_gaps,
        generate_roadmap,
        generate_interview_questions
    ]
)

# 5. Create the App container for CLI and WebUI compatibility
app = App(
    name="careermate",
    root_agent=root_agent
)

