# Python Development Guidelines

## Project Structure Awareness
- Always check project structure first before running commands
- Look for virtual environment directories (venv/, .venv/, env/)
- Understand the relationship between backend/frontend directories

## Virtual Environment Rules
- Python projects MUST use virtual environments
- Always activate venv before installing dependencies or running Python code
- Check if venv exists and where it's located before attempting activation
- Use correct path for venv activation (e.g., backend/venv/bin/activate)

## Pre-execution Checks
Before running any Python commands, ALWAYS verify:
1. Current working directory is correct (e.g., should be in backend/ for backend tasks)
2. Virtual environment is activated (check for `(venv)` in prompt or use `which python`)
3. Required dependencies are installed
4. Database files/directories don't have naming conflicts

## Command Execution
- Never run Python commands without checking if venv is activated
- Use correct working directory for commands
- Verify environment setup before attempting fixes
- For FastAPI development: use `uvicorn main:app --reload` for development server
- For debugging/testing: use `python main.py` for direct execution

## Debugging Process
1. Check project structure and locate venv
2. Verify current working directory
3. Activate virtual environment and confirm activation
4. Install/verify dependencies
5. Check for file/directory conflicts (e.g., .db files created as directories)
6. Then attempt to run or debug code

## Common Patterns
- Backend Python projects: usually have venv in backend/ directory
- Always use `source path/to/venv/bin/activate` before pip install
- Check `python --version` and `which python` after venv activation
- Use `python main.py` for debugging, `uvicorn main:app --reload` for development server

## FastAPI Specific
- Development: `uvicorn main:app --host 0.0.0.0 --port 8000 --reload`
- Debug/Test: `python main.py` (includes uvicorn.run() in __main__ block)
- Production: `uvicorn main:app --host 0.0.0.0 --port 8000`