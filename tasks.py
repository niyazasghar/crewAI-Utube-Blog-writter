"""
tasks.py (COMMENTED) - CrewAI Tasks Definitions
==============================================

What this file does
- Defines the work units that agents execute.
- Tasks specify:
  - description: instructions for the agent
  - expected_output: format expectations (soft constraint)
  - tools: tool access for that task
  - agent: who runs it
  - async_execution/output_file: runtime + output behavior

Important: Code is unchanged. Only comments were added.
"""

from crewai import Task
from tools import yt_tool
from agents import blog_researcher,blog_writer

# =====================================================================
# 1) Research Task
# =====================================================================
#
# Goal:
# - identify the best matching video for {topic} inside the channel
# - extract detailed content (likely transcript-based)
#
# expected_output is important because it becomes the handoff artifact to the next task.
# In production, consider using JSON schema for a strict handoff.
research_task = Task(
  description=(
    "Identify the video {topic}."
    "Get detailed information about the video from the channel video."
  ),
  expected_output='A comprehensive 3 paragraphs long report based on the {topic} of video content.',
  tools=[yt_tool],
  agent=blog_researcher,
)

# =====================================================================
# 2) Writing Task
# =====================================================================
#
# Goal:
# - produce blog content from the topic and gathered information
#
# output_file writes result to disk as markdown.
write_task = Task(
  description=(
    "get the info from the youtube channel on the topic {topic}."
  ),
  expected_output='Summarize the info from the youtube channel video on the topic{topic} and create the content for the blog',
  tools=[yt_tool],
  agent=blog_writer,
  async_execution=False,
  output_file='new-blog-post.md'
)
