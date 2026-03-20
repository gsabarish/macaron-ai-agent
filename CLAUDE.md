# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A CrewAI-based AI agent that answers questions about macaron recipes using a local PDF knowledge source (`knowledge/macaron_recipe.pdf`) and Ollama for both LLM inference and embeddings. No external API keys required.

## Prerequisites

- Ollama running locally: `ollama serve`
- Models pulled: `ollama pull llama3.1` and `ollama pull nomic-embed-text`
- UV package manager installed

## Setup and Running

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip3 install crewai
pip3 install crewai_tools

# Run the script
crewai run
```

## Dependencies

- `crewai[tools]>=0.152.0` — core framework (agents, tasks, crews, knowledge sources, ChromaDB RAG)
- `ollama/llama3.1` — LLM for agent reasoning (pulled via Ollama)
- `nomic-embed-text` — embedding model for PDF chunking and semantic search (pulled via Ollama)

Python: `>=3.10, <=3.13`. Managed via UV; build backend is Hatchling.

## Commands

```bash
# Install dependencies
crewai install

# Run the agent (interactive Q&A)
crewai run

# Train over N iterations
crewai train <n_iterations> <output_file>

# Replay from a specific task checkpoint
crewai replay <task_id>

# Test over N iterations
crewai test <n_iterations> <model_name>
```

## Architecture

The project uses the **CrewAI** framework with a single-agent, single-task sequential pipeline:

- **`crew.py`** — Defines the `MacaronRecipeExpert` crew using `@CrewBase`, `@agent`, `@task`, `@crew` decorators. Wires the PDF knowledge source and Ollama embedder (`nomic-embed-text`) to ChromaDB for RAG.
- **`main.py`** — Entry point functions (`run`, `train`, `replay`, `test`) invoked via `crewai` CLI or `pyproject.toml` scripts.
- **`config/agents.yaml`** — Agent role, goal, and backstory for `macaron_recipes_expert_agent`.
- **`config/tasks.yaml`** — Task description and expected output for `answer_question_task`. Uses `{question}` as the input placeholder.
- **`knowledge/macaron_recipe.pdf`** — Primary knowledge source; chunked and embedded at startup into ChromaDB.

## Key Configuration

- LLM model: set via `MODEL` in `.env` (default: `ollama/llama3.1`)
- Embedding model: hardcoded in `crew.py` as `nomic-embed-text` via Ollama at `http://localhost:11434`
- Knowledge source PDF path: set in `crew.py` → `PDFKnowledgeSource(file_paths=[...])`

## Customization Points

| What | Where |
|------|-------|
| LLM model | `.env` → `MODEL=ollama/<model>` |
| Embedding model | `crew.py` → `embedder.config.model` |
| Knowledge source | Replace PDF in `knowledge/`, update `file_paths` in `crew.py` |
| Agent behavior | `config/agents.yaml` |
| Task behavior | `config/tasks.yaml` |

## Repo updates

- ALWAYS run "Git add .", "git commit -m ..." and git push 
- ALWAYS ask for confirmation when running each command

