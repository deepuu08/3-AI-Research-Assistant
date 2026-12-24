# Week 3 Mini Project — AI Research Assistant

A beginner-friendly multi-agent research assistant with a Gradio web interface.

## What it does

The project runs a three-agent workflow:

1. **Research Agent** — searches the web for a topic using DuckDuckGo and collects titles, URLs, and snippets.
2. **Summarizer Agent** — converts the search results into concise key findings. If an OpenAI API key is configured, it uses an LLM; otherwise it uses an API-free fallback.
3. **Report Agent** — creates a structured report with an executive summary, findings, analysis, limitations, conclusion, and references.

The Gradio interface lets a user enter a topic, choose the number of sources, select a report style, and view findings, the report, and sources.

## Project structure

```text
week3_ai_research_assistant/
├── app.py
├── agents/
│   ├── __init__.py
│   ├── research_agent.py
│   ├── summarizer_agent.py
│   └── report_agent.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup (Windows + VS Code)

### 1. Extract the ZIP
Extract the folder and open it in VS Code.

### 2. Create a virtual environment
Open the VS Code terminal in the project folder:

```bash
py -m venv venv
venv\Scripts\activate
```

If `py` is not recognized, try `python` instead.

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. (Optional) Enable LLM-powered output
Copy `.env.example` to `.env` and add your OpenAI API key. Then load the environment variables before launching:

```bash
pip install python-dotenv
```

Add these two lines at the very top of `app.py`, before importing the agents:

```python
from dotenv import load_dotenv
load_dotenv()
```

Without an API key, the app still runs, but summarization and report generation use the included fallback logic. The web-search agent still needs an internet connection.

### 5. Run the application

```bash
python app.py
```

Open the local Gradio URL printed in the terminal (usually `http://127.0.0.1:7860`).

## How to test

Try these example topics:
- Recent advances in generative AI
- Retrieval augmented generation (RAG)
- AI applications in precision agriculture

Enter a topic, select 5 sources, choose a report style, and click **Research this topic**.

## Architecture

```text
User
 |
 v
Gradio UI
 |
 v
Research Agent -----> DuckDuckGo web search
 |
 v
Summarizer Agent ---> OpenAI LLM (optional) / fallback
 |
 v
Report Agent -------> OpenAI LLM (optional) / fallback
 |
 v
Findings + Structured Report + Source Links
```

## Notes and limitations

- This is an educational prototype, not an autonomous fact-checking system.
- Search snippets can be incomplete. Open the references and verify claims before using them in an academic submission.
- The optional OpenAI API is billed separately and requires a valid API key. Never upload or share your `.env` file.
- This project uses a simple sequential multi-agent design. CrewAI/AutoGen can be added later, but separate agent classes make the workflow easier to understand and demonstrate.

## Suggested demonstration explanation

"My project is an AI Research Assistant built using a multi-agent architecture. The first agent searches the web and collects relevant sources. The second agent summarizes the retrieved information into key findings. The third agent generates a structured research report. I used Gradio to provide a simple interface where users can enter a topic and view the findings, report, and source links. The LLM-powered steps are optional, so the prototype can also run with a fallback mode."

## Troubleshooting

- **No search results:** Check your internet connection and try a simpler topic.
- **ModuleNotFoundError:** Activate the virtual environment and run `pip install -r requirements.txt`.
- **OpenAI authentication error:** Check the API key in `.env`; or remove it to use fallback mode.
- **Gradio URL does not open:** Keep the terminal running while using the app.
