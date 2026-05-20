# agentic-ai-content-writer

A small Python project using **CrewAI** that autonomously researches, writes, and reviews articles or LinkedIn posts on any given topic — powered by a self-policing 3-agent crew.

---

## CrewAI Concepts Implemented

- **Agent** — 3 agents defined with `role`, `goal`, `backstory`, `llm`, `tools`, and `max_iter=3`
- **Task** — One task per agent: research, write, and review
- **Crew** — All 3 agents assembled into a crew running in `sequential` process mode

---

## Agent Flow

```
Researcher  →  Writer  →  Reviewer
 (GPT-4o-mini)  (GPT-4o-mini)  (Gemma via Ollama)
```

### Agent 1 — Researcher
- Receives the topic as input
- Uses a `WebsiteSearchTool` to search the internet (up to 3 iterations)
- Finds relevant insights and passes output to the Writer
- Powered by **OpenAI GPT-4o-mini**

### Agent 2 — Writer
- Takes the Researcher's output and writes a ~200-word article
- Creates sub-sections and catchy phrasing
- Powered by **OpenAI GPT-4o-mini**

### Agent 3 — Reviewer
- Reviews the article for word count, factual accuracy, and grammar
- Approves the article before it is returned to the user
- Powered by **Gemma (via Ollama)** — intentionally a different model family so it brings a different reasoning style to the review step

> The 3-agent crew acts as a **self-policing team**: Research → Create → Approve

---

## Setup

**Install dependencies:**
```bash
pip install crewai 'crewai[tools]'
```

**Set your OpenAI API key** in a `.env` file:
```
OPENAI_API_KEY=your-key-here
```

**Run Gemma locally via Ollama** (for the Reviewer agent):
```bash
ollama pull gemma3
ollama serve
```

**Run the program:**
```bash
python main.py
```

---

## Screenshots

### Agent 1 — Researcher
![Agent 1](image.png)

### Agent 2 — Writer
![Agent 2](image-1.png)

### Agent 3 — Reviewer
![Agent 3](image-2.png)

### Final Output
![Output](image-3.png)
