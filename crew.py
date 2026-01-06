"""
crew.py (COMMENTED) - Crew Orchestration
=======================================

What this file does
- Imports agents + tasks
- Assembles a Crew
- Runs the workflow with `crew.kickoff(...)`

Workflow
topic input -> research task -> write task -> outputs blog + prints result

Important: Code is unchanged. Only comments were added.
"""

from crewai import Crew,Process
from agents import blog_researcher,blog_writer
from tasks import research_task,write_task


# =====================================================================
# Assemble the Crew
# =====================================================================
#
# Crew config:
# - agents: available workers
# - tasks: what to execute
# - process=sequential: runs tasks one-by-one (research then write)
# - memory=True: shared memory across tasks (in addition to agent-level memory)
# - cache=True: enables caching (useful while experimenting)
# - max_rpm=100: caps requests per minute (avoid provider rate limits)
# - share_crew=True: can share telemetry depending on CrewAI settings (avoid for private data)
crew = Crew(
  agents=[blog_researcher, blog_writer],
  tasks=[research_task, write_task],
  process=Process.sequential,  # Optional: Sequential task execution is default
  memory=True,
  cache=True,
  max_rpm=100,
  share_crew=True
)

# =====================================================================
# Run (Kickoff)
# =====================================================================
#
# kickoff() injects inputs into templates like {topic} in:
# - agent goals
# - task descriptions
result=crew.kickoff(inputs={'topic':'AI VS ML VS DL vs Data Science'})
print(result)
