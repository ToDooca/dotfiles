# Dotfiles context

Handoff notes from the sessions that restructured this repo (Dec 11-13 2026). Read before changing anything.

## Machine and stack

- Arch / EndeavourOS, X11, Qtile 0.37 + qtile-extras, zsh + oh-my-zsh (`agnoster` theme), Alacritty, picom, dunst, rofi, nvim.
- Repo lives at `~/.local/src/sh/dotfiles`. Configs are **symlinked** from `~/.config` into the repo
  (`alacritty dunst herdr nvim picom qtile rofi zellij`), so the live desktop reads the repo working tree directly.
  - Checking out another branch instantly changes the running desktop. Test risky work in a git worktree
    (`git worktree add ../dotfiles-experimental <branch>`) instead of switching branches in this repo.
  - `~/.config/pulse` is a real directory (not linked); `.config/pulse/cookie` is untracked on purpose.
- Desktop (hostname `Can`, 192.168.100.2): AMD GPU, 3 monitors (`DisplayPort-0`, `DisplayPort-1`, `HDMI-A-0`),
  set up in `.xprofile` (only when `DisplayPort-0` is connected). Laptop (hostname `rin`, 192.168.100.7): same repo,
  same branch. From the desktop, `ssh rin` works (key auth, `ConnectTimeout 5`); the reverse is not set up.
- Global Claude setup (both machines' `~/.claude/CLAUDE.md`, `settings.json`, skills, per-project memory, the
  usage status line) lives in the private repo `~/.local/src/sh/claude-config`, synced by Claude session
  hooks. Its own `CLAUDE.md` explains it; Claude may commit and push that repo without asking, no other.

## One branch for desktop and laptop

- There is only `master`. The old `workstation` (laptop) branch was deleted from GitHub; its last commit was
  `eeb854b`. Do not recreate per-machine branches.
- `qtile/config.py` detects the hardware at load time:
  - laptop = a `BAT*` entry in `/sys/class/power_supply`; backlight from `/sys/class/backlight`.
  - Laptop gets battery (one critical `notify-send` below 15% while discharging), brightness (scroll =
    `brightnessctl`, plus XF86MonBrightness keys) widgets (Wi-Fi was dropped: nm-applet in the tray covers it), and
    RAM/CPU/temp on its main bar. Desktop gets headset and mouse battery widgets; RAM/CPU/temp are on the
    side monitors only.
- Screens come from `generate_screens(outputs)` (one bar per output). `reconfigure_screens = is_laptop`.
  - Screens and the shared widget set are cached and **reused**. Qtile only tears down old screens whose
    geometry changed, so rebuilding them stacks duplicate bars and crashes the second Systray
    ("Only one Systray can be used").
  - Widgets shared across bars are mirrored by Qtile.

## Qtile details worth knowing

- Theme dict in `config.py`, `THEME = os.getenv("QTILE_THEME", "midnight")`. `midnight` is the current look
  (floating 36 px bar, 8 px gaps, top margin 5 px, FiraCode Nerd Font Bold everywhere). `purple` is the old look.
  - midnight palette: base `#221e33` (bar `#2a2540f0`, lightened for the eyes), pills/surface `#3e3563`, secondary/border `#5a4e8c`,
    primary `#b8a8ee`, muted `#a39bc4`, text `#ece6f5`, warn `#f7768e`, ok `#8fd6a6`.
  - Qtile-only colours, tuned for eye comfort (the user found high contrast painful):
    - `highlight` `#e5cde9`: focused window border only. The user rejected brighter white (`#ece6f5`) and
      pinker shades (`#e6c3e3`, `#deb3dc`).
    - `bar_border` `#6a5e9c`: bar outline and inactive window borders (kept identical on purpose).
    - `subtext` `#bdb3dd`: all bar values; only the clock and the Spotify title stay bright `#ece6f5`.
    - The current-workspace block is lavender `#b8a8ee` (primary).
  - The same palette is used in Alacritty, rofi (`rofi/midnight-colors.rasi`), dunst and herdr
    (`terminal` theme plus `[theme.custom]` overrides). Change them together.
  - The user found the first darker version hard on the eyes: keep clear contrast between bar and pills,
    and between the terminal background and ANSI black (agnoster draws the `user@host` pill in ANSI black).
- Widgets that show a value next to an icon use bold bar text with `_bar_icon()` (icon font, `size="larger"`).
  Icon-only widgets use `icon_font` at fontsize 17.
- Volume widget (`wpctl`): scroll ±5% (capped at 100%), middle-click mute, click toggles the pavucontrol
  scratchpad dropdown.
- Float rules: `_centered_floats` lists `Match` objects with a size as a fraction of the screen; the
  `client_managed` hook sizes and centers them. CoreCtrl is `corectrl`. Battle.net runs through
  Lutris/Proton and shows up as `wm_class=steam_app_default, title="Battle.net"` (match on both; Proton
  games share that class). Battle.net also goes to group 7.
- Workspace labels are Nerd Font icons (1 browser, 2-4 numbered filled circles, 5 asterisk/agents (Claude-style; robot, brain and wand were rejected), 6 `{}`/IDE,
  7 gamepad, 8 film, 9 chat). GroupBox2 (fontsize 16) uses the "FiraCode Nerd Font Propo" variant: regular Nerd Font icons
  overflow their advance width, which pushed them off-center in the highlight box.
  - A `mod+ctrl+r` restart restores the previous session's group labels, so a `startup` hook reapplies the
    configured labels.
- Bar style (modeled on a r/unixporn KDE bar): the bar window is transparent and every widget carries the same
  grouped `_bar_shape` RectDecoration (fill = bar colour, radius 10, 2 px `bar_border` outline), so together they draw
  one rounded bordered bar. The end spacers are 12 px; narrower than the radius clips the corners.
  - No pills except Spotify (`_pill`, padding_y 7, theme `pill` `#4b427a` with bright `#ece6f5` title text (soft text was unreadable on it), corner radius 6: 9 looked like an
    ellipse, and the user tried 7 and preferred 6). The Spotify pill decoration is NOT grouped: a second group
    decoration would split the bar shape. Groups of widgets are separated by thin `divider()` Seps.
  - Workspaces (GroupBox2 rules): filled lavender block on this screen's group, dim `#5a4e8c` block for a group
    shown on another monitor, plain text for occupied groups, empty groups hidden. No underlines (user removed them).
    `when(urgent=True)` is never checked by qtile-extras, so urgency uses a `func` rule.
  - `_SpotifyWidget` hides the icon and end cap when Mpris2 text is empty (paused or stopped), so the pill vanishes.
  - Systray icons show a slightly different background (Systray turns the `#rrggbbaa` fill into a wrong ARGB
    backpixel). The user accepted it; a fix was tried and dropped. Don't spend effort on it.
  - Font stays FiraCode Nerd Font Bold (user compared regular).
- Screenshots: `Print` runs `flameshot gui`. Flameshot is pinned at 12.1.0 (`IgnorePkg = flameshot` in
  /etc/pacman.conf) on the desktop: 13.0+ goes through xdg-desktop-portal on X11 (monitor picker, canvas behind
  windows). The user tried maim + Satty and rejected it (paint-like editor, picom blurs Satty). Don't suggest
  upgrading or replacing flameshot.
- Volume sits left of the Spotify pill on both machines; the system tray is in a WidgetBox drawer (arrow
  button, closed by default). The volume keys control Spotify via `playerctl`, not system volume.
- Laptop-only space savers (1920x1080 screen): Spotify title 160 px instead of 230, CPU and temperature share one
  group without the thermometer icon. The clock is the same as the desktop. The user doesn't want a smaller bar
  font (already at the readability limit) or a drawer for CPU/temperature.
- CheckUpdates has `foreground=warn_pink`: re-layouts reset text to `foreground`, which left the count white
  on the laptop after screen reconfigures.
- Dunst notifications sit at `offset = (22, 62)`.
- Group 7 (games) uses the Max layout (with the usual gaps, so windows clear the bar), which is also in the `mod+Tab` cycle.
  WoW Forever (Battle.net via Lutris) runs windowed: `GxMaximize "0"` in its `Config.wtf` (outside the repo).
- Keys changed this session: `mod+n` = close all notifications; `mod+ctrl+f` = reset window sizes
  (normalize); `mod+v` = clipboard history (`clipmenu` via rofi); `mod+shift+a` = agents workspace.
- `autostart.sh` runs once per login (`startup_once`), not on `mod+ctrl+r` restarts. It starts picom,
  nitrogen, the power manager and `clipmenud` (a bash script, so detect it with `pgrep -f bin/clipmenud`).
- Removed on purpose, do not re-add: night light / redshift (it lagged and the user uninstalled it), the
  old battery notifier scripts, the arc-dark rofi themes.
- Not wanted for now (offered, declined): screen locker, power-menu button, starship/zoxide/lazy nvm.

## Agentic workspace (group 5)

- Switched from zellij to herdr 0.9.5 on Dec 12 2026 (AUR package `herdr-bin`, prebuilt; update with `yay`,
  never `herdr update`). `.config/zellij/` is still in the repo, unused, until the user decides to drop it.
- `mod+shift+a` focuses group 5 and opens or refocuses an Alacritty with `--class agents` running
  `~/.config/herdr/bin/agent`, which attaches to herdr's default session (picom gives class `agents` the same
  80% opacity as Alacritty).
- Prefix is `Ctrl g` (herdr's default `Ctrl b` is Claude's "background"). Alt keys match the old zellij
  setup: `Alt hjkl/arrows` focus, `Alt n` split right, `Alt f` zoom, `Alt i/o` move tab. Herdr lists
  keys with `Ctrl g ?`.
- `Alt a` is a popup running `agent`: fzf picker over `$PWD` and `fd -d 2 ~/.local/src`. Each project is a
  Space labelled after the folder with a shell in that cwd (no auto-Claude). Start fresh with `claude`,
  resume with `claude -c` / `claude -r`, optionally `claude --name <project>`. Picking an open project
  focuses its Space. The root pane is renamed to the project.
- `Ctrl g c` is herdr's plain new tab (in the current Space). `Ctrl g i` cheat sheet popup
  (`herdr/agents/help.md`), `Ctrl g m` MCP menu popup (`agent-mcp`, catalog `herdr/agents/mcp-servers.tsv`).
- Yazi was removed from the agentic workspace (Dec 12 2026); Claude's `@path` covers file references.
- Herdr CLI returns JSON (`jq`); panes get `HERDR_PANE_ID`/`HERDR_WORKSPACE_ID`, custom commands get
  `HERDR_ACTIVE_*` and `HERDR_SOCKET_PATH`. Test with a named session (`HERDR_SESSION=x`, start it with
  `setsid -f herdr server`, then `herdr server stop` and `herdr session delete x`). Runtime files in
  `~/.config/herdr` are gitignored.
  - Claude usually runs inside a herdr pane, and the inherited `HERDR_SOCKET_PATH` beats `HERDR_SESSION`: a test
    command then hits the user's LIVE session. Clear it first: `env -u HERDR_SOCKET_PATH -u HERDR_PANE_ID
    -u HERDR_TAB_ID -u HERDR_WORKSPACE_ID -u HERDR_ENV HERDR_SESSION=x herdr ...`.
  - `HERDR_CONFIG_PATH=/path/config.toml` points a session (and `herdr config check`) at another config.
- Sounds (`[ui.sound]`): WoW interface sounds, done = quest complete, needs input = quest accepted. They were
  extracted from the WotLK 3.3.5a client's `common.MPQ` (`/run/mount/SATA_SSD/Games/WOTLK/...`) with a
  stdlib-only Python MPQ reader, trimmed and normalised to -26 LUFS, saved as mp3 in `herdr/sounds/`.
  That folder is gitignored (Blizzard audio, public repo); the two used mp3s were copied to the laptop.
  herdr only plays them for agents in a Space that isn't focused. For the focused Space, a Claude hook in
  claude-config (`bin/long-turn-sound`) plays quest complete when a turn took 60 s or more (Dec 13 2026).
- Look (Dec 13 2026, chosen from three test variants): `[theme.custom]` pins herdr's UI to the midnight palette
  (sidebar `#1c1929`, active row `#3e3563`), status symbols instead of dots, every pane framed,
  key hints on the right of the tab bar, sidebar rows with a blank line between entries (Space names lavender, branch cyan).
- Gallery "mods"/"layouts" on herdr.dev appear to target the herdr desktop app (`~/.config/herdr-app`), not this TUI.
  The TUI takes plugins (`herdr plugin install owner/repo`, unreviewed, full user rights): review code first.
  Reviewed herdr-reviewr and herdr-annotate (Dec 13 2026, both clean); the user declined both. No plugins installed.
- `claude` inside herdr is a zsh function (`.zshrc`): it splits a pane to the right, names it after the project
  and runs `command claude <args>` there, keeping the shell. Subcommands (auth, mcp, ...), -p, --help/--version,
  non-tty use and anything outside herdr run in place; `command claude` always does.
- The right side of the (top) tab bar holds key hints instead of the clock: alt+a project, alt+n split,
  ctrl+g x close, ctrl+g u usage, ctrl+g ? keys. The user dropped the menu, zoom and agents hints. herdr has one bar:
  tabs and hints can only sit together, top or bottom; the user prefers top.
- `Ctrl g Ctrl g` sends a literal Ctrl+g to the pane; in Claude that opens the prompt in `$EDITOR` (nano,
  which the user wants to keep).
- `Ctrl g u` popup (`bin/agent-usage`): Claude 5-hour and weekly limits with reset times, plus the latest
  session's cost labelled "estimated API value, not billed on a subscription" (the user is on Pro, flat price). It reads
  `~/.cache/claude-usage/personal.json`, which the Claude status line writes; the status line itself lives in
  the private `~/.local/src/sh/claude-config` repo (global Claude config shared by both machines).
- Declined (Dec 13 2026): `herdr integration install claude` (herdr keeping the Spaces is enough; the user
  re-runs Claude), desktop notifications/toasts (people see them during calls; sound only), worktrees,
  jump-to-notification.

## Conventions

- Commenting style (also in `.cursor/rules/commenting-style.mdc`): no docstrings; sparse `#` comments only
  where something is not obvious; match the existing style.
- Validate Qtile changes with `qtile check -c .config/qtile/config.py`, then the user restarts with
  `mod+ctrl+r`.
- Safe visual testing: run Xvfb on `:99` and start Qtile with a throwaway `HOME`/`XDG_CACHE_HOME` so
  `autostart.sh` does not spawn a second picom or clipmenud. Never `pkill` broad patterns like
  `picom -b` (it can kill the live compositor on `:0`).
- Live Qtile IPC socket on the desktop is for `DISPLAY=:0.0`.
- Commit messages: short, plain sentences describing the change.

## Status

- The Dec 11 setup (Qtile, herdr basics) is verified live on both machines. The Dec 13 changes (games
  gaps, sounds, herdr look, key hints, `claude` wrapper, `Ctrl g u`) are live on the desktop.
- Laptop (Dec 13): sounds copied, logged out of the old OnyxIQ Team account and into the personal Pro account,
  claude-config cloned and linked. Its dotfiles are at `8e7c5d3`: it needs `git pull`, `herdr server
  reload-config` and new shells (or `source ~/.zshrc`).
- The Claude usage status line works on the desktop (verified Dec 13 02:41: `~/.cache/claude-usage/personal.json`
  is written, so `Ctrl g u` has data).
- Laptop setup: `sudo pacman -S brightnessctl jq clipmenu ttf-firacode-nerd`, `yay -S herdr-bin`,
  `ln -s ~/.local/src/sh/dotfiles/.config/herdr ~/.config/herdr`,
  restart Qtile.
- Local branch `experimental` is fully merged into master and can be deleted.
- The user is new to herdr (docs: https://herdr.dev/tui/docs/).
