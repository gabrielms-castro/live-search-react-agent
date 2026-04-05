# Search ReAct Agent with LangGraph

This project implements a **Reason and Act (ReAct) Agent** using [LangGraph](https://github.com/langchain-ai/langgraph) and [Tavily Search](https://tavily.com/). It allows the agent to reason through complex queries and perform real-time web searches to provide accurate answers.

---

### 🚀 Getting Started

#### Prerequisites
- [Python 3.13+](https://www.python.org/)
- [Poetry](https://python-poetry.org/docs/#installation)

#### 1. Clone the repository
```bash
git clone https://github.com/gabrielms-castro/live-search-react-agent.git
cd react-agent
```

#### 2. Install the dependencies
```bash
poetry install
```

#### 3. Environment Setup
Create a .env file in the root directory and add your API keys:

```bash
cp .env.example .env
```

Make sure to fill in your `TAVILY_API_KEY` and your LLM provider key (e.g., `OPENAI_API_KEY`). 

I used [Groq](https://console.groq.com/home)

---

### 🛠️ Development & Usage
To start the LangGraph development server with hot-reload:

```bash
poetry run langgraph dev
```

This will spin up the local API. You can then use the **LangGraph Studio** (local or web) to interact with and visualize the agent's graph.

---

### 🧪 Project Structure
* `src/react_agent/agent.py`: Main graph logic and state definition.
* `src/react_agent/tools/`: Customs local tools