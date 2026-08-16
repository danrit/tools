# Claude Session to Markdown

To export the full transcript + stats

At the end of the session, in the same folder, run `~/claude_export_session.sh session.md`

Note that there are a few options to get the same data from a past session, in a different folder.

## Context

The builtin command /export [filename] is "treated as a plain instruction and wrote a curated summary - not a literal transcript dump. Claude Code doesn't expose a first-class "dump conversation to file" command. The session content lives in a raw JSONL transcript file on disk, not in a format that any slash command automatically exports." 

export in a "human-readable" document required processing, upon my request Claude create a script for that. As usual with Claude the script is ridiculously long and likely non-time-robust, but that will have to do for now!