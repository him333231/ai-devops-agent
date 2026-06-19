# Autonomous AI DevOps Agent (MCP)

An end-to-end continuous monitoring system that watches log files, detects errors, uses an LLM to generate code fixes, validates them via local tests, and raises a GitHub Pull Request autonomously. Built on the Model Context Protocol (MCP) architecture.

## Architecture
- **Framework:** FastAPI
- **Scheduler:** APScheduler
- **MCP Server:** FastMCP SDK
- **AI Providers:** Pluggable OpenAI (gpt-4) / Gemini (gemini-pro)

## Setup
1. Clone the repository.
2. Run `cp .env.example .env` and populate API keys and GitHub tokens.
3. Install dependencies: `pip install -r requirements.txt`

## Running Locally
Run `uvicorn app.main:app --reload`.

## Running with Docker
Run `docker-compose up --build`.