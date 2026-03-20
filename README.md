# Macaron Recipe Expert

A simple CrewAI agent that answers questions about macaron recipes using a local PDF knowledge source and Ollama (llama3.1). No external API keys required.

## How It Works

| Step | What It Does |
|------|--------------|
| **1. Crew Setup** | Load CrewAI framework, agent/task configs, and PDF knowledge source |
| **2. PDF Ingestion** | Chunk and embed `macaron_recipe.pdf` into ChromaDB using `nomic-embed-text` |
| **3. User Input** | Prompt the user for a macaron-related question |
| **4. Retrieval** | Embed the question and retrieve relevant PDF chunks via semantic search |
| **5. Agent Reasoning** | The "Macaron Recipes Expert" agent uses `llama3.1` to answer from retrieved context |
| **6. Output** | Display the answer to the user |

## Prerequisites

- Python >=3.10, <=3.13
- [Ollama](https://ollama.ai/) installed and running
- [UV](https://docs.astral.sh/uv/) package manager

## Setup

### 1. Install Ollama models

```bash
ollama pull llama3.1
ollama pull nomic-embed-text
ollama serve
```

### 2. Install dependencies

```bash
pip install uv
crewai install
```

### 3. Configure environment

Copy or create a `.env` file in the project root:

```env
MODEL=ollama/llama3.1
OLLAMA_BASE_URL=http://localhost:11434
```

## Usage

Run the agent:

```bash
crewai run
```

You'll be prompted for a question about macaron recipes. The agent will search the PDF knowledge source and return an answer.

### Example

```
Please enter your question: How many egg whites do I need for the macaron recipe?

# Agent reads the PDF, retrieves relevant sections, and answers your question
```

### Other Commands

| Command | Description |
|---------|-------------|
| `crewai run` | Interactive Q&A (prompts for a question) |
| `crewai train <n> <output_file>` | Train the crew over N iterations |
| `crewai replay <task_id>` | Replay crew from a specific task checkpoint |
| `crewai test <n> <model_name>` | Test crew execution over N iterations |

## Project Structure

```
.
├── .env                        # Ollama model and base URL config
├── pyproject.toml              # Dependencies and script entry points
├── knowledge/
│   ├── macaron_recipe.pdf      # PDF knowledge source (primary)
│   └── user_preference.txt    # User context metadata
└── src/macaron_recipe_expert/
    ├── main.py                 # Entry point (run, train, replay, test)
    ├── crew.py                 # Crew, agent, task wiring + embedder config
    ├── config/
    │   ├── agents.yaml         # Agent role, goal, backstory
    │   └── tasks.yaml          # Task description and expected output
    └── tools/
        └── __init__.py         # Custom tools (empty - none defined)
```

## Customizing

| What to Change | Where |
|----------------|-------|
| LLM model | `.env` - set `MODEL=ollama/<model_name>` |
| Embedding model | `crew.py` - update `embedder.config.model` |
| Knowledge source | Replace PDF in `knowledge/`, update `file_paths` in `crew.py` |
| Agent behavior | `config/agents.yaml` - edit role, goal, backstory |
| Task behavior | `config/tasks.yaml` - edit description, expected output |

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Ollama connection error | Make sure `ollama serve` is running |
| Model not found | Run `ollama pull llama3.1` and `ollama pull nomic-embed-text` |
| Knowledge source timeout / "timed out in upsert" | Use an embedding-optimized model (`nomic-embed-text`), not a generative model |
