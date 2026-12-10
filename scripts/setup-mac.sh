#!/usr/bin/env bash
# One-command local setup (macOS or Linux). Safe to re-run. Installs nothing without asking.
set -u
cd "$(dirname "$0")/.."

ok()   { printf '  [ok]   %s\n' "$1"; }
warn() { printf '  [todo] %s\n' "$1"; }

echo "== AI System Design: local setup =="

command -v git >/dev/null     && ok "git"      || warn "install git"
command -v python3 >/dev/null && ok "python3 ($(python3 --version 2>&1))" || warn "install python3"

if command -v uv >/dev/null; then ok "uv (needed for the Colab MCP server)"
else warn "uv missing. Install: brew install uv   (or: pip install uv)"; fi

if [ -n "${TAVILY_API_KEY:-}" ]; then ok "TAVILY_API_KEY is set (value not shown)"
else warn "TAVILY_API_KEY not set. Add 'export TAVILY_API_KEY=...' to ~/.zshrc. Never commit it. Optional: without it, use your AI tool's built-in web search."; fi

if python3 tools/research.py --help >/dev/null 2>&1; then ok "tools/research.py runs"
else warn "tools/research.py failed to start"; fi

# Optional: register the official Colab MCP server with Claude Code (local only, needs a browser tab on Colab)
if command -v claude >/dev/null && command -v uv >/dev/null; then
  printf 'Register the Colab MCP server with Claude Code (user scope)? [y/N] '
  read -r ans
  if [ "$ans" = "y" ] || [ "$ans" = "Y" ]; then
    claude mcp add --scope user colab-mcp -- uvx git+https://github.com/googlecolab/colab-mcp \
      && ok "colab-mcp registered" || warn "registration failed; see docs/mac-setup.md"
  fi
fi

echo "Next: read docs/mac-setup.md (Remote Control, other AI tools, Colab)."
