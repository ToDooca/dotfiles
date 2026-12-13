# Agentic workspace cheat sheet

q closes this popup · / searches · edit: ~/.config/herdr/agents/help.md

## Workspace

Spaces and tabs are different: a Space is one project, a tab is a view inside that project.

| Key / command        | What it does                                                        |
|----------------------|---------------------------------------------------------------------|
| mod+shift+a (Qtile)  | Go to group 5 and open/focus the agents terminal (herdr)            |
| Alt+a                | Project picker -> new Space with a shell (or focus it)              |
| claude [args]        | Opens Claude in a new pane to the right; this shell stays (command claude: here) |
| agent <dir>          | Same from any shell; outside herdr it attaches afterwards           |
| Ctrl+g c             | New tab inside the current Space (plain shell)                      |
| sidebar              | Spaces = projects; Agents = each Claude (named after its project)   |
| Ctrl+g g             | Jump to any agent; b/w/i/d filter blocked/working/idle/done         |
| Ctrl+g i / Ctrl+g m  | This sheet / the MCP server helper                                  |
| Ctrl+g u             | Claude usage: 5-hour session and weekly limits, reset times         |

Closing the terminal only detaches: herdr and every Claude keep running.
Reopen with mod+shift+a. `herdr server stop` really ends everything.

## Herdr basics (Ctrl+g ? lists every key, the mouse works everywhere)

All keys go to Claude by default. Alt shortcuts work directly; everything else is
Ctrl+g followed by a single key.

| Key                  | Action                                         |
|----------------------|------------------------------------------------|
| Alt+arrows / hjkl    | Move focus between panes                       |
| Alt+n                | New pane (split right)                         |
| Alt+f                | Zoom the focused pane (again to unzoom)        |
| Alt+i / Alt+o        | Move tab left / right                          |
| Ctrl+g c             | New tab (plain shell in this Space)            |
| Ctrl+g n / p / 1..9  | Next / previous / numbered tab                 |
| Ctrl+g Shift+t / Shift+x | Rename / close tab                         |
| Ctrl+g v / -         | Split right / split down                       |
| Ctrl+g x             | Close pane                                     |
| Ctrl+g r             | Resize mode                                    |
| Ctrl+g [             | Copy/scroll mode (/ search, v select, y copy)  |
| Ctrl+g w             | Workspace navigation                           |
| Ctrl+g Shift+n / Shift+d | New / close workspace                      |
| Ctrl+g b             | Show/hide the sidebar                          |
| Ctrl+g q             | Detach (everything keeps running)              |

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
| @path             | Reference a file (Claude autocompletes paths)                  |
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
- One project per Space (`Alt+a`); in the shell run `claude`, `claude -c` (continue), or `claude -r` (resume). Extra Claudes: Alt+n then start another.
- /compact before switching to an unrelated subtask; /clear when starting something new.
- Project MCP servers go in .mcp.json (Ctrl+g m, scope "project") so they're versioned with the repo.
