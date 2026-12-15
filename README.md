# CrewAI Agent

A Python project built with [CrewAI](https://www.crewai.com/) that uses AI agents to research topics and transform findings into well-written content. The project demonstrates a sequential research and writing workflow for AI-related subjects.

## Features

- Research agents for finding and analyzing current information
- Data-science and market-analysis capabilities
- AI-powered content generation
- CrewAI task orchestration
- Serper web search integration
- Markdown-formatted research reports and blog posts

## Project Structure

```text
crewai-agent/
├── pyproject.toml
├── README.md
└── src/
    └── crewai_agent/
        ├── __init__.py
        ├── crew.py
        ├── agents/
        │   ├── researcher_agent.py
        │   └── writer_agent.py
        ├── tasks/
        │   └── tasks.py
        └── tools/
            ├── docs_tool.py
            ├── file_tool.py
            └── tools.py
```

## Requirements

- Python 3.14 or newer
- A supported LLM provider or local Ollama installation
- Internet access for web-search tools
- Serper API key for `SerperDevTool`

## Installation

Clone the repository and enter the project directory:

```bash
git clone <your-repository-url>
cd crewai-agent
```

Install dependencies with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

## Environment Variables

Set the API key required by the Serper search tool:

```bash
# macOS or Linux
export SERPER_API_KEY="your-serper-api-key"

# Windows PowerShell
$env:SERPER_API_KEY="your-serper-api-key"
```

If you are using an OpenAI-compatible provider, also configure its required environment variables according to your provider's documentation.

## Usage

Run the CrewAI workflow:

```bash
uv run python src/crewai_agent/crew.py
```

The project includes separate agent, task, and tool modules under `src/crewai_agent`. You can update the topic and task instructions in `src/crewai_agent/tasks/tasks.py` or modify the agents in `src/crewai_agent/agents/`.

## Example Workflow

1. The research agent searches for recent developments on a topic.
2. The gathered information is organized into a structured research report.
3. The writing agent converts the report into an engaging, accessible article or blog post.
4. The generated content is saved as Markdown when an output file is configured.

## Development

Run the package entry point:

```bash
uv run crewai-agent
```

## Configuration

The example agents support several CrewAI settings, including:

- Agent role and goal
- Backstory and system prompts
- Search and file tools
- Maximum iterations and execution time
- Code execution
- Delegation
- Sequential or parallel task processing

## License

Add a license file and specify the project's license here.