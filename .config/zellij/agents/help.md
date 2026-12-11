# Agentic workspace cheat sheet

q quits this viewer (Enter reruns it) · / searches · edit: ~/.config/zellij/agents/help.md

## Workspace

| Key / command        | What it does                                                        |
|----------------------|---------------------------------------------------------------------|
| mod+shift+a (Qtile)  | Go to group 5 and open/focus the agents terminal                    |
| Alt+a (zellij)       | Project picker -> new tab: yazi file tree + Claude (or focus it)    |
| agent <dir>          | Same from any shell; outside zellij it attaches the session         |
| tab names            | One tab per project; Claude's own title shows on the pane frame     |
| help / mcp tabs      | This sheet and the MCP server helper                                |

Closing the terminal only detaches: the "agents" session and every Claude keeps running.
Reopen with mod+shift+a. `zellij ls` lists sessions, `zellij kill-session agents` ends it.

## File tree (yazi sidebar)

| Key            | Action                                                 |
|----------------|--------------------------------------------------------|
| j / k, h / l   | Down / up, parent dir / enter dir                      |
| Enter          | Open file in a floating editor pane ($EDITOR)          |
| Space          | Select file (multi-select)                             |
| @              | Type @path for selected files into the Claude pane     |
| /  ,  z        | Find in dir, sort menu, jump with fzf                  |
| .              | Toggle hidden files                                    |
| ~ or F1        | Full yazi key list                                     |

## Zellij basics (the bottom bar always shows the current keys)

All keys go to Claude by default. Alt shortcuts work directly; everything else is
Ctrl+g followed by a single letter (Esc backs out).

| Key                  | Action                                         |
|----------------------|------------------------------------------------|
| Alt+arrows / hjkl    | Move focus between panes (and tabs at edges)   |
| Alt+n                | New pane                                       |
| Alt+f                | Show/hide floating panes                       |
| Alt+ +/-             | Resize                                         |
| Alt+i / Alt+o        | Move tab left / right                          |
| Ctrl+g t, then n/x/r | Tab: new / close / rename                      |
| Ctrl+g p, then r/d/x | Pane: split right / split down / close         |
| Ctrl+g p, then f     | Fullscreen the focused pane                    |
| Ctrl+g s             | Scroll the pane's output (f search, e edit)    |
| Ctrl+g o, then d     | Detach (session keeps running)                 |
| Ctrl+g Ctrl+q        | Quit zellij (stops every Claude in it)         |

## Claude Code: launching

| Command                                 | What it does                                  |
|-----------------------------------------|-----------------------------------------------|
| claude                                  | Interactive session in the current dir        |
| claude -c                               | Continue the last conversation here           |
| claude -r [name or id]                  | Resume a conversation (picker without arg)    |
| claude -n <name>                        | Name the session (prompt box, /resume, title) |
| claude --model opus / sonnet / fable    | Pick the model                                |
| claude --effort low..max                | Reasoning effort for the session              |
| claude --permission-mode plan           | Start in plan mode (also: acceptEdits, auto)  |
| claude -w [name]                        | Work in a fresh git worktree                  |
| claude --add-dir <dir>                  | Give access to another directory              |
| claude -p "prompt"                      | One-shot, prints the answer (scripts, pipes)  |
| claude --bg "prompt"                    | Run in the background, prints an id           |
| claude agents / attach <id> / logs <id> | List, open, or read background sessions       |
| claude --safe-mode                      | Start with all customizations off (debugging) |
| claude doctor / claude update           | Health check / update                         |

## Claude Code: in-session

| Input             | What it does                                                   |
|-------------------|----------------------------------------------------------------|
| Shift+Tab         | Cycle permission modes (normal, accept edits, plan, ...)       |
| Esc               | Interrupt Claude                                               |
| Esc Esc           | Rewind to an earlier message                                   |
| @path             | Reference a file (or press @ in the file tree)                 |
| !command          | Run a shell command directly                                   |
| Shift+Enter       | New line in the prompt                                         |

## Slash commands (type / for the full live list)

| Command               | What it does                                                    |
|-----------------------|-----------------------------------------------------------------|
| /goal <objective>     | Keep working across turns until the objective is verified done  |
| /loop <interval> ...  | Re-run a prompt or command on an interval                       |
| /schedule             | Schedule agents to run later or on a cron                       |
| /init                 | Create a CLAUDE.md with project instructions                    |
| /compact [focus]      | Summarize the conversation to free context                      |
| /clear                | Start fresh in the same session                                 |
| /context              | Show what is using the context window                           |
| /autocompact          | Configure when auto-compaction kicks in                         |
| /model  /effort  /fast| Switch model, reasoning effort, fast mode                       |
| /mcp                  | MCP server status and OAuth logins                              |
| /agents               | Manage subagents                                                |
| /code-review          | Review the current changes                                      |
| /security-review      | Security review of the current changes                          |
| /simplify             | Clean up recently changed code                                  |
| /ultrareview          | Cloud multi-agent review of the branch                          |
| /batch                | Large change split across parallel agents                       |
| /update-config        | Change settings.json by describing it (hooks, permissions...)   |
| /fewer-permission-prompts | Suggest an allowlist from your past sessions                |
| /rename               | Rename the session                                              |
| /usage  /insights     | Plan usage, and a report on how you use Claude Code             |
| /config  /output-style| Settings, response style                                        |
| /doctor               | Diagnose the installation                                       |

## Tips

- Start big tasks in plan mode (Shift+Tab), approve the plan, then let it run.
- Put build/test commands and conventions in CLAUDE.md (/init) so every session knows them.
- One project per tab, several Claudes per project via Alt+n + `claude -w` (separate worktrees).
- /compact before switching to an unrelated subtask; /clear when starting something new.
- Project MCP servers go in .mcp.json (mcp tab, scope "project") so they're versioned with the repo.
