#!/usr/bin/env bash
# export-session.sh — export a Claude Code session JSONL to readable markdown
#
# Usage:
#   export-session.sh [OPTIONS] [output.md]
#
# Options:
#   -s <session-id>   Session UUID to export (default: most recent in current project)
#   -p <project-dir>  Encoded project path under ~/.claude/projects/ (default: derived from cwd)
#   -l                List available sessions for the current project and exit
#   -u                Print token usage and cost summary instead of transcript
#   -h                Show this help
#
# Examples:
#   export-session.sh                          # export latest session, print to stdout
#   export-session.sh out.md                   # export latest session to out.md
#   export-session.sh -l                       # list sessions for current project
#   export-session.sh -u                       # print usage stats for latest session
#   export-session.sh -s e277a8d9 out.md       # export specific session (prefix ok)
#   export-session.sh -u -s e277a8d9           # usage stats for specific session

set -euo pipefail

CLAUDE_DIR="$HOME/.claude/projects"

usage() {
  sed -n '2,/^$/p' "$0" | sed 's/^# \{0,1\}//'
  exit 0
}

# Derive encoded project path from cwd (mirrors Claude Code's encoding: / -> -, . -> -)
encoded_path() {
  echo "$1" | sed 's|/|-|g; s|\.|-|g'
}

PROJECT_PATH=""
SESSION_ID=""
LIST_ONLY=false
STATS_ONLY=false
OUTPUT=""

while getopts ":s:p:luh" opt; do
  case $opt in
    s) SESSION_ID="$OPTARG" ;;
    p) PROJECT_PATH="$OPTARG" ;;
    l) LIST_ONLY=true ;;
    u) STATS_ONLY=true ;;
    h) usage ;;
    *) echo "Unknown option: -$OPTARG" >&2; exit 1 ;;
  esac
done
shift $((OPTIND - 1))
OUTPUT="${1:-}"

# Resolve project directory
if [[ -z "$PROJECT_PATH" ]]; then
  PROJECT_PATH="$(encoded_path "$(pwd)")"
fi

PROJECT_DIR="$CLAUDE_DIR/$PROJECT_PATH"

if [[ ! -d "$PROJECT_DIR" ]]; then
  echo "No Claude sessions found for project: $PROJECT_DIR" >&2
  exit 1
fi

# List mode
if $LIST_ONLY; then
  echo "Sessions for project: $PROJECT_PATH"
  echo ""
  ls -lt "$PROJECT_DIR"/*.jsonl 2>/dev/null | awk '{print $6, $7, $8, $9}' | while read -r date time _ path; do
    uuid=$(basename "$path" .jsonl)
    size=$(wc -c < "$path" | tr -d ' ')
    printf "  %s  %s  %s  (%s bytes)\n" "$date" "$time" "$uuid" "$size"
  done
  exit 0
fi

# Resolve session file
if [[ -n "$SESSION_ID" ]]; then
  JSONL=$(ls "$PROJECT_DIR"/*.jsonl 2>/dev/null | grep "$SESSION_ID" | head -1)
  if [[ -z "$JSONL" ]]; then
    echo "No session matching '$SESSION_ID' found in $PROJECT_DIR" >&2
    exit 1
  fi
else
  JSONL=$(ls -t "$PROJECT_DIR"/*.jsonl 2>/dev/null | head -1)
  if [[ -z "$JSONL" ]]; then
    echo "No session files found in $PROJECT_DIR" >&2
    exit 1
  fi
fi

SESSION_UUID=$(basename "$JSONL" .jsonl)

# ---------------------------------------------------------------------------
# Stats mode: aggregate token usage per model
# ---------------------------------------------------------------------------
print_stats() {
  jq -rs '
    [.[] | select(.type == "assistant") | {
      model:       .message.model,
      input:       (.message.usage.input_tokens                // 0),
      output:      (.message.usage.output_tokens               // 0),
      cache_write: (.message.usage.cache_creation_input_tokens // 0),
      cache_read:  (.message.usage.cache_read_input_tokens     // 0)
    }] |
    group_by(.model) |
    map({
      model:       .[0].model,
      input:       (map(.input)       | add),
      output:      (map(.output)      | add),
      cache_write: (map(.cache_write) | add),
      cache_read:  (map(.cache_read)  | add)
    }) |
    "| Model | Input | Output | Cache Write | Cache Read |",
    "| --- | --- | --- | --- | --- |",
    (.[] | "| \(.model) | \(.input) | \(.output) | \(.cache_write) | \(.cache_read) |")
  ' "$JSONL"
  echo ""
  echo "Session: $SESSION_UUID"
}

# ---------------------------------------------------------------------------
# Transcript extraction
# ---------------------------------------------------------------------------
extract() {
  jq -r '
    select(.type == "user" or .type == "assistant") |
    .type as $role |
    .message.content |
    if type == "string" then
      "[" + ($role | ascii_upcase) + "]\n" + . + "\n"
    elif type == "array" then
      map(
        if .type == "thinking" then
          if (.thinking | length) > 0 then "[THINKING]\n" + .thinking + "\n" else "" end
        elif .type == "text" then
          if (.text | length) > 0 then "[" + ($role | ascii_upcase) + "]\n" + .text + "\n" else "" end
        elif .type == "tool_use" then
          "[TOOL CALL: " + .name + "]\n" + (.input | tostring) + "\n"
        elif .type == "tool_result" then
          "[TOOL RESULT]\n" + (
            if .content == null then "(empty)"
            elif (.content | type) == "string" then .content
            elif (.content | type) == "array" then (.content | map(.text // "") | join(""))
            else (.content | tostring)
            end
          ) + "\n"
        else ""
        end
      ) | map(select(length > 0)) | join("\n")
    else ""
    end
  ' "$JSONL"
}

if $STATS_ONLY; then
  print_stats
  exit 0
fi

header() {
  echo "# Session Transcript: $SESSION_UUID"
  echo ""
  echo "## Transcript"
  echo ""
}

if [[ -n "$OUTPUT" ]]; then
  { header; extract; echo ""; echo "---"; echo "## Usage"; echo ""; print_stats; } > "$OUTPUT"
  echo "Exported session $SESSION_UUID -> $OUTPUT ($(wc -l < "$OUTPUT") lines)" >&2
else
  header
  extract
  echo ""
  echo "---"
  echo "## Usage"
  echo ""
  print_stats
fi
