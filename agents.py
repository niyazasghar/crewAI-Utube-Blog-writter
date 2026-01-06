"""
agents.py (COMMENTED) - CrewAI Agents Definitions
=================================================

What this file does
- Defines the *people* in your workflow: the Researcher and the Writer.
- Each Agent is basically:
  - a role + goal + backstory (prompting)
  - optional tools they can call
  - optional memory and delegation settings

Mental model
User topic -> Researcher agent collects information -> Writer agent turns it into a blog post

Important: Code is unchanged. Only comments were added.
"""

from crewai import Agent
from tools import yt_tool

from dotenv import load_dotenv
load_dotenv()

import os
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MODEL_NAME"]="gpt-4-0125-preview"


# =====================================================================
# 1) Agent: Blog Researcher (YouTube)
# =====================================================================
#
# This agent's job is to:
# - locate the most relevant video for {topic} from the target channel
# - fetch transcript / key content using the YouTube tool
#
# Key parameters:
# - role: identity label used in prompting
# - goal: the actual objective (be concrete)
# - verbose: prints internal execution traces (useful for debugging)
# - memory: maintains context across steps (does NOT guarantee correctness)
# - backstory: extra instruction to shape domain expertise + writing style
# - tools: what the agent can call (yt_tool here)
# - allow_delegation: whether the agent can delegate work to other agents
#
# IMPORTANT GOTCHA:
# Your code uses `verboe=True` (typo). Many CrewAI versions expect `verbose=True`.
# Per your instruction we don't change code, but if execution fails, fix this first.
blog_researcher=Agent(
    role='Blog Researcher from Youtube Videos',
    goal='get the relevant video transcription for the topic {topic} from the provided Yt channel',
    verboe=True,
    memory=True,
    backstory=(
       "Expert in understanding videos in AI Data Science , MAchine Learning And GEN AI and providing suggestion" 
    ),
    tools=[yt_tool],
    allow_delegation=True
)

# =====================================================================
# 2) Agent: Blog Writer
# =====================================================================
#
# This agent's job is to:
# - turn the research into a clear blog post
#
# Note:
# - allow_delegation=False: writer will not delegate; it should just write.
# - Writer also has yt_tool. In a cleaner design, writer might rely only on researcher output
#   to avoid duplicate tool calls, but this is fine for learning.
blog_writer=Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from YT video',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],
    allow_delegation=False
)
