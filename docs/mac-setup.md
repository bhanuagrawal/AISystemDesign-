# Local setup (Mac) and switching AI tools

This repo is public. Never commit keys, personal info, or private repo names (see AGENTS.md).

## 1. Get the code
```bash
git clone -b <branch> <repo-url> AISystemDesign && cd AISystemDesign
./scripts/setup-mac.sh
```
Use the branch the work was pushed to until it is merged to the default branch.

## 2. Keys (local only)
```bash
echo 'export TAVILY_API_KEY=your-key' >> ~/.zshrc   # your own Tavily account; not committed
```
Tavily is separate from any Claude or other AI subscription; it has its own credits.
Without it, the agent uses its built-in web search/fetch.

## 3. Continue from your phone via Remote Control (Claude Code)
1. In the Claude desktop app on the Mac: Settings, Claude Code, Remote Control. Add this repo folder.
2. Start a Claude Code session in that folder. It then shows up in the Claude app on your phone.
3. Run `/research <topic>`. Output goes to `research/topics/`.

## 4. Use another AI tool (OpenCode, Codex, Cursor, ...)
- Instructions live in **AGENTS.md** (the common convention). Most tools read it automatically.
  `CLAUDE.md` only imports it, so there is one source of truth.
- The research procedure is plain steps in AGENTS.md plus `python3 tools/research.py`, which needs only Python.
  In a tool without Claude's `/research`, say: "Follow the Research procedure in AGENTS.md for <topic>."
- Tool-specific files (`.claude/`) are thin wrappers. Add the same for another tool if wanted, never duplicate rules.

## 5. Colab experiments
See `experiments/README.md`.
