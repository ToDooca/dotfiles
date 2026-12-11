# <p align="center"><font color="darkcyan" >**Du custom dotfiles**</font></p>


## <font color="teal">Dependencies:</font>

- [Qtile](http://www.qtile.org/)
- [qtile-extras](https://github.com/qtile-extras/qtile-extras) (for extended widgets)
- [Alacritty](https://alacritty.org/)
- [Dunst](https://dunst-project.org/)
- [Rofi](https://github.com/davatorium/rofi)
- [Picom](https://wiki.archlinux.org/title/picom)
- [Neovim](https://neovim.io/)
- [Nerd Fonts](https://www.nerdfonts.com/)

## <font color="teal">Description:</font>

This is my custom dotfiles for my Arch based Linux system, but my config files should work on any Linux system as long as you have the required dependencies installed.

As my desktop environment I use qtile, and as my terminal emulator I use alacritty.

Along the files, you will find I use dunst for notifications, rofi for application launching and searching, and picom for compositing.

You will also find that I have a neovim config as well, which I don't use as my main editor, but I'm aspiring to!

### Qtile setup

The Qtile config provides a top bar on every connected screen with a scratchpad for dropdown terminals and apps. Keybind summary (mod = Super/Windows key):

| Keybind | Action |
|---------|--------|
| mod+Return | Terminal |
| mod+d | Rofi drun |
| mod+a | Rofi combi |
| mod+w | Browser |
| mod+Tab | Next layout |
| mod+1..9 | Switch groups |
| mod+alt+n | Toggle notifications |
| mod+m | Spotify dropdown |
| mod+0 | Power/session logout |

**Widgets:** GroupBox, headset battery, mouse battery (Logitech G502 X Lightspeed, read from the kernel `hidpp_battery` sysfs node), notifications, Spotify/Mpris2, clock, calendar, package updates, keyboard layout, RAM, CPU, thermal sensor. Systray on primary screen only.

**Desktop and laptop from one branch:** the config checks the hardware at startup. If `/sys/class/power_supply/BAT*` exists it loads the laptop widgets (battery with a low-battery notification, backlight brightness, Wi-Fi) and brightness keys instead of the headset/mouse widgets. Bars are generated per connected monitor, and on the laptop they are rebuilt when monitors are plugged in or removed.

**Optional dependencies:** `headsetcontrol` (headset battery), `playerctl` (media keys), `dunst` (notifications), `brightnessctl` and NetworkManager/`nmcli` (laptop brightness and Wi-Fi).

**Theme switching:** Set `QTILE_THEME` environment variable or edit `THEME` in `config.py`. `midnight` (default) is a refined purple with a floating, translucent bar and FiraCode Nerd Font everywhere; the same palette is used in Alacritty, rofi (`rofi/midnight-colors.rasi`), dunst and zellij. `purple` is the original look.

**Extras:** volume widget (scroll to change, middle-click mute, click for pavucontrol), clipboard history on `mod+v` (`clipmenu` through rofi), night light via `redshift` (`mod+ctrl+n` toggles; location in `.config/redshift/redshift.conf`). Needs `pacman -S clipmenu redshift` and `ln -s ~/.local/src/sh/dotfiles/.config/redshift ~/.config/redshift`.

Nerdfont is used for icons in all of my config files, as well as the FiraCode font.

### Agentic workspace (group 5)

`mod+shift+a` opens (or focuses) an Alacritty window on group 5 attached to a persistent [Zellij](https://zellij.dev/) session called `agents`:

- one tab per project, with a [yazi](https://yazi-rs.github.io/) file tree on the left and Claude Code on the right
- `Alt+a` opens a project picker (fzf over `$CODE`) and adds a tab, or focuses it if it's already open
- a `help` tab with a cheat sheet (Claude flags, slash commands like `/goal`, zellij and yazi keys)
- an `mcp` tab with a menu around `claude mcp add/list/remove`, driven by `.config/zellij/agents/mcp-servers.tsv`
- `@` in the file tree types `@path` for the selected files into the Claude pane

Closing the window only detaches; the session and every Claude keep running. Everything lives in `.config/zellij/` (scripts in `bin/`, sidebar yazi config in `yazi/`). Needs `zellij`, `yazi`, `fzf`, `fd` and `claude`; `glow` is optional for a nicer cheat sheet. Link it with `ln -s ~/.local/src/sh/dotfiles/.config/zellij ~/.config/zellij`.

## <font color="teal">Installation:</font>

**Warning:** If you want to give my dotfiles a try, you should first fork this repository, review the code, and remove things you don't want or need. Don't blindly use my settings unless you know what that entails. Use at your own risk!

> **Note**: I do not currently have a script to install my dotfiles, hence I install my dependencies manually, but I will be working on creating one in the future.

## <font color="teal">Screenshots:</font>

> ToDo - Add screenshots
