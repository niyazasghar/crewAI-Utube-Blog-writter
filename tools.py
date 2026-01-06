"""
tools.py (COMMENTED) - Tools Layer
=================================

What this file does
- Defines tool(s) that agents can call.
- Here: YouTube channel search tool scoped to a single channel.

Important: Code is unchanged. Only comments were added.
"""

from crewai_tools import YoutubeChannelSearchTool

# This tool searches within the given channel handle.
# youtube_channel_handle='@krishnaik06' means:
# - All searches are scoped to Krishnaik's channel.
# - The agent can query by topic to find relevant videos.
#
# Note:
# Tool behavior depends on transcript availability and the tool's internal API usage.
yt_tool = YoutubeChannelSearchTool(youtube_channel_handle='@krishnaik06')
