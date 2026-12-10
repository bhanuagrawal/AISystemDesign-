# Experiments (Colab / GPU)

Goal: small hands-on tests (load a model, try memory/RAG ideas, light fine-tuning) while studying system design.

## Run a notebook
1. Open https://colab.research.google.com, File, Open notebook, GitHub tab, paste this repo's URL, pick a notebook.
2. Runtime, Change runtime type, GPU (T4 on the free tier when available).
3. Run cells. Save outputs to Google Drive, because the Colab disk resets between sessions.

## Colab limits (third-party figures, approximate; Google does not publish exact numbers)
Free GPU is not guaranteed, idle sessions are cut after roughly 90 minutes, and a session lasts about 12 hours at most.
Check the Colab FAQ for current values.

## Let an AI agent drive Colab (optional)
Google's open-source Colab MCP server bridges a local agent to a Colab notebook open in your browser.
It must run on your own machine, so it works from the Mac, not from a cloud container.
Config (from the project README; verify against it before use):
```json
"mcpServers": { "colab-mcp": { "command": "uvx", "args": ["git+https://github.com/googlecolab/colab-mcp"], "timeout": 30000 } }
```
`scripts/setup-mac.sh` can register it for Claude Code. Other tools: add the same block to their MCP config.
Google also documents a hosted Colab API MCP (`create_runtime`, `execute_code`) that needs Google Cloud auth; not set up here.

## Notebooks
- `00_gpu_check.ipynb`: confirms the GPU and runs a tiny model.
