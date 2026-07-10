import os

os.environ["GOOGLE_API_KEY"] = "Your_Api_key"

from google.adk.agents import LlmAgent # type: ignore
import prompt

from tools.file_access import (
    read_file,
    write_file,
    create_python_file,
)

from tools.command_runner import run_command
from tools.project_planner import create_project_plan
from tools.task_manager import create_task_list
from tools.report_generator import generate_report

manager_agent = LlmAgent(
    name="ProjectManagerAgent",
    model="gemini-2.5-flash",
    description="AI Software Project Manager",
    instruction=prompt.SYSTEM_PROMPT,
    tools=[
        read_file,
        write_file,
        create_python_file,
        run_command,
        create_project_plan,
        create_task_list,
        generate_report,
    ],
)