# CrewAI YouTube-to-Blog Project — Notes (Files + Flow)

## What you built
A simple multi-agent workflow:
1) Researcher agent finds the most relevant YouTube video for a topic and extracts useful content.
2) Writer agent turns that research into a blog post.
3) The Crew runs tasks sequentially (research -> write).
4) Output is written to `new-blog-post.md`.

---

## How the files connect

**tools.py**
- Defines `yt_tool` (YouTube search scoped to a channel)

**agents.py**
- Defines `blog_researcher` and `blog_writer`
- Both agents can call `yt_tool`
- Loads `.env` and sets OpenAI key + model name via environment vars

**tasks.py**
- `research_task` runs on `blog_researcher`
- `write_task` runs on `blog_writer` and writes `new-blog-post.md`

**crew.py**
- Builds `Crew(agents=[...], tasks=[...])`
- Runs `kickoff(inputs={'topic': ...})`

---

## Mental model diagram
Topic input  
→ Research Task (Researcher + YouTube tool)  
→ Research output (3 paragraphs report)  
→ Write Task (Writer)  
→ Output: `new-blog-post.md`

---

## Important gotchas

### 1) `verboe=True` typo
Most CrewAI versions expect `verbose=True`. If your run errors, fix that first.

### 2) Writer tool access
Cleaner pattern for reliability:
- Researcher uses tools
- Writer uses researcher output only
Reason: reduces duplicate tool calls and keeps writing grounded.

### 3) Output format is weakly enforced
`expected_output` is a soft instruction.
If you want predictable pipelines, use:
- structured JSON between tasks
- strict headings in blog output

### 4) Privacy
`share_crew=True` may share telemetry depending on configuration.
Avoid this for private topics/data unless you know exactly what is shared.

### 5) Rate limits
`max_rpm=100` must match your provider limits to avoid throttling.

---

## Improvements a real GenAI engineer would add
- Add metadata in research output (video URL, title, publish date).
- Add a validator step (structure + factual consistency).
- Add retries/timeouts for tool calls.
- Add caching per topic.
- Add evaluation tests across a set of topics.
