# Bash scripts

## claude_session_to_markdown.sh

Exports a Claude Code session JSONL transcript to readable markdown and/or prints a token usage summary.

Download:

```bash
curl -o claude_session_to_markdown.sh https://raw.githubusercontent.com/danrit/tools/main/bash/claude_session_to_markdown/claude_session_to_markdown.sh
chmod +x claude_session_to_markdown.sh
```

Usage:

```bash
# Export the latest session + token usage for the current project directory to a markdown file
./claude_session_to_markdown.sh session.md

# Print token usage and cost summary for a specific session (UUID prefix works)
./claude_session_to_markdown.sh -u -s e277a8d9
```
