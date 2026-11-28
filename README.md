# INVENTIO

### An AI-Powered Scientific Research and Discovery Agent

INVENTIO is an AI-powered research assistant designed to support scientific investigation, reasoning, computation, and discovery.

The long-term vision is to build a modular scientific research agent that can assist researchers in physics and eventually expand into other scientific disciplines.

## Current Development Status

INVENTIO is under active development. The current implementation includes:

- Gemini-powered physics question answering.
- Command-line interface.
- Physics calculators: force, weight, kinetic energy, and spring force.
- Unit conversion and dimensional validation.
- Projectile motion simulation and trajectory visualization.
- Environment-based API configuration.
- Structured JSON Lines interaction logging.
- Automated test suite (51 tests passing).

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

The project is organized into modular components:

- __main__.py: Command-line interface and application entry point.
- agent.py: Main agent logic.
- llm.py: Gemini API integration.
- config.py: Environment-based configuration.
- logger.py: Structured interaction logging.
- physics.py: Physics calculations.
- validation.py: Unit and dimensional validation.
- simulation.py: Physics simulations.
- visualization.py: Simulation graph generation.
- tests/: Automated tests.

## Technology Stack

- Python 3.11+
- Google Gemini API
- NumPy
- Matplotlib
- Pint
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

Run INVENTIO from the project root.

### Ask a physics question

    python -m inventio "Explain Newton's second law."

### Calculate force

    python -m inventio --calculate force --mass 10 --acceleration 5

### Calculate weight

    python -m inventio --calculate weight --mass 2

### Calculate kinetic energy

    python -m inventio --calculate kinetic-energy --mass 2 --velocity 3

### Calculate spring force

    python -m inventio --calculate spring-force --spring-constant 100 --displacement 0.05

### Convert units

    python -m inventio --convert 100 cm m

### Check dimensional compatibility

    python -m inventio --check-dimensions kg m

### Simulate projectile motion

    python -m inventio --simulate projectile --velocity 20 --angle 45

Generate a trajectory graph:

    python -m inventio --simulate projectile --velocity 20 --angle 45 --plot

Generated graphs are saved in the outputs/ directory.

## Testing

Run the automated test suite:

```bash
python -m pytest -q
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

| Milestone | Description | Status |
|---|---|---|
| M0 | Foundation: CLI, Gemini integration, logging, tests | Completed |
| M1 | Physics calculators | Completed |
| M2 | Scientific validation and dimensional analysis | Completed |
| M3 | Computation, simulation, and visualization | Completed |
| M4 | Research planning and controlled tool execution | Planned |
| M5 | Scientific literature retrieval and evidence-backed research | Planned |
| M6 | Scientific reasoning and hypothesis evaluation | Planned |
| M7 | Structured scientific research reports | Planned |

## Core Principles

- Evidence before conclusions.
- Research before responses.
- Hypotheses must not be presented as established discoveries.
- Scientific calculations should be independently validated.
- Reproducibility and traceability are essential.
- Every major component should be modular and testable.

## Project Status

INVENTIO is an evolving research and development project. Completed features represent the current implementation; planned roadmap items are future objectives.
