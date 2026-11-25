# INVENTIO

### An AI-Powered Scientific Research and Discovery Agent

INVENTIO is an AI-powered research assistant designed to support scientific investigation, reasoning, computation, and discovery.

The long-term vision is to build a modular scientific research agent that can assist researchers in physics and eventually expand into other scientific disciplines.

## Current Development Status

INVENTIO is currently in its foundational development stage.

The initial implementation includes:

- Gemini LLM integration.
- A basic physics question-answering agent.
- Command-line interaction.
- Environment-based API configuration.
- Structured JSON Lines interaction logging.
- Automated tests for agent behaviour and logging.

Advanced research capabilities are planned but have not yet been implemented.

## Project Vision

The long-term objectives include:

1. Scientific question answering with evidence-based reasoning.
2. Systematic scientific literature reviews.
3. Scientific hypothesis generation.
4. Mathematical calculations and physical simulations.
5. Experimental data analysis.
6. Identification of research gaps and unexplored problems.
7. Scientific validation and reproducibility.
8. Research report generation.

## Current Architecture

The current implementation is organized into these modules:

- `__main__.py`: Command-line entry point.
- `agent.py`: Main agent logic.
- `llm.py`: Gemini API integration.
- `config.py`: Environment-based configuration.
- `logger.py`: JSON Lines interaction logging.

The project also contains automated tests in the `tests/` directory.

## Technology Stack

- Python 3.11+
- Google Gemini API
- Pydantic Settings
- pytest
- Git

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd INVENTIO
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -e .
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Never commit your actual API key.

## Usage

Run INVENTIO from the project root:

```bash
python -m inventio "Explain Newton's second law."
```

## Testing

Run the automated test suite:

```bash
pytest -q
```

## Logging

INVENTIO records each agent interaction in `logs/agent_logs.jsonl`.

Each record contains:
- Timestamp
- User question
- Model name
- Execution status
- Response or error details

## Development Roadmap

The project will be developed incrementally through the following milestones:

- **M0 — Foundation:** Basic physics question-answering agent, Gemini integration, CLI, logging, and automated tests.
- **M1 — Physics Tools:** Mathematical calculators and basic physics formulas.
- **M2 — Scientific Validation:** Dimensional analysis, unit checks, and physics-based validation.
- **M3 — Computation and Simulation:** Numerical computation and physical simulations.
- **M4 — Research Planning:** Structured planning and controlled tool execution.
- **M5 — Literature Research:** Scientific paper retrieval and evidence-backed research.
- **M6 — Scientific Reasoning:** Advanced reasoning, hypothesis evaluation, and critical analysis.
- **M7 — Research Reporting:** Structured scientific reports with traceable evidence.

Future development may include experimental data analysis, hypothesis generation, and expansion into other scientific disciplines.

## Core Principles

- Evidence before conclusions.
- Research before responses.
- Hypotheses must not be presented as established discoveries.
- Scientific calculations should be independently validated.
- Reproducibility and traceability are essential.
- Every major component should be modular and testable.

## Project Status

INVENTIO is under active foundational development. The roadmap describes planned capabilities; it does not imply that those capabilities have already been implemented.
