# ai-engineering-notes-and-labs
A structured collection of AI engineering notes, course assignments, sample projects, and hands-on experiments covering LLM workflows, RAG pipelines, agentic architectures, and MCP servers.

## Setup

This project uses [uv](https://docs.astral.sh/uv/) to manage the Python environment.

### 1. Install uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh   # Linux / macOS
# Windows (PowerShell): powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
uv --version
```

### 2. Clone the repo and sync the environment

```bash
git clone <repo-url>
cd ai-engineering-notes-and-labs

uv sync                             # creates .venv (downloads Python if needed) and installs locked deps
source .venv/bin/activate           # Windows: .venv\Scripts\activate
```

Dependencies are declared in `pyproject.toml` and pinned in `uv.lock`.

### 3. Configure API keys

Create a `.env` file in the project root (it is git-ignored):

```bash
OPENROUTER_API_KEY=your-key-here
```

### 4. Start working

```bash
jupyter lab
```

If a notebook can't find the environment, register it as a kernel:

```bash
python -m ipykernel install --user --name ai-engineering-labs
```

### Adding a package

```bash
uv add <package>        # updates pyproject.toml and uv.lock
uv remove <package>
```

`uv add` updates `pyproject.toml` and `uv.lock` for you. Anyone who clones the repo gets the same versions with `uv sync`.

You can also skip activation and run commands directly: `uv run jupyter lab`.

> **Note:** `requirements.txt` is no longer needed. Its packages were imported into
> `pyproject.toml` with `uv add -r requirements.txt`, so you can delete it.
