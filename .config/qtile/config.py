#   ________        _        ____             __ _      ____
#  / / /  _ \ _   _( )___   / ___|___  _ __  / _(_) __ _\ \ \   Copyright (c) 2022 Dušan Stanković
# / / /| | | | | | |// __| | |   / _ \| '_ \| |_| |/ _` |\ \ \
# \ \ \| |_| | |_| | \__ \ | |__| (_) | | | |  _| | (_| |/ / /
#  \_\_\____/ \__,_| |___/  \____\___/|_| |_|_| |_|\__, /_/_/   http://www.github.com/ToDooca
#                                                  |___/
import json
import os
import subprocess
from libqtile import hook, qtile
from libqtile import bar, layout, widget
from libqtile.config import Drag, Group, Key, KeyChord, Match, Screen, ScratchPad, DropDown
from libqtile.lazy import lazy
from qtile_extras.widget.decorations import RectDecoration
from qtile_extras.widget.groupbox2 import GroupBoxRule
from qtile_extras import widget as qtile_extras_widget

terminal = os.getenv("terminal", "alacritty")
browser = os.getenv("browser", "floorp")
_xmodmap_cmd = "xmodmap " + os.path.expanduser("~/.Xmodmap")

mod = "mod4"
alt = "mod1"
shift = "shift"
control = "control"
mouse_left = "Button1"
mouse_middle = "Button2"
mouse_right = "Button3"
scroll_up = "Button4"
scroll_down = "Button5"

_POWER_SUPPLY_DIR = "/sys/class/power_supply"
_BACKLIGHT_DIR = "/sys/class/backlight"


def _first_entry(path, predicate=lambda entry: True):
    try:
        return next((e for e in sorted(os.listdir(path)) if predicate(e)), None)
    except OSError:
        return None


# Same config runs on the desktop and the laptop; hardware decides which widgets/keys load
laptop_battery = _first_entry(_POWER_SUPPLY_DIR, lambda e: e.startswith("BAT"))
backlight = _first_entry(_BACKLIGHT_DIR)
is_laptop = laptop_battery is not None


def _player(action, players="spotify,%any"):
    return lazy.spawn(f"playerctl --player={players} {action}")


def _vol(amount):
    return lazy.spawn(f"padefault volume-focus {amount}")


@lazy.function
def _toggle_notifications(qtile):
    subprocess.run(["dunstctl", "set-paused", "toggle"], check=False, timeout=2)
    notif = qtile.widgets_map.get("notifications")
    if notif is not None:
        notif.force_update()


_AGENT_BIN = os.path.expanduser("~/.config/herdr/bin/agent")


@lazy.function
def _agents_workspace(qtile):
    # Reuse the open agents terminal; herdr keeps every agent running when the window is closed
    group = qtile.groups_map["5"]
    group.toscreen()
    for win in group.windows:
        if "agents" in (win.get_wm_class() or []):
            group.focus(win)
            return
    qtile.spawn([terminal, "--class", "agents", "-e", _AGENT_BIN])


#   ____      _
#  / ___|___ | | ___  _ __ ___
# | |   / _ \| |/ _ \| '__/ __|
# | |__| (_) | | (_) | |  \__ \
#  \____\___/|_|\___/|_|  |___/
#

THEME = os.getenv("QTILE_THEME", "midnight")

themes = {
    "purple": {
        "primary": "#827397",
        "secondary": "#4d4c7d",
        "background": "#363062",
        "warn": "#ff5677",
        "accent": "#e9d5da",
        "ok": "#1ab96d",
        "transparent": "#00000000",
        "bar": "#00000000",
        "font": "Fira Code Bold",
        "gap": 0,
    },
    # Refined purple; same palette in alacritty, rofi, dunst and herdr
    "midnight": {
        "primary": "#b8a8ee",
        "secondary": "#5a4e8c",
        "background": "#3e3563",
        "warn": "#f7768e",
        "accent": "#ece6f5",
        "highlight": "#e5cde9",
        "bar_border": "#6a5e9c",
        "subtext": "#bdb3dd",
        "pill": "#4b427a",
        "ok": "#8fd6a6",
        "transparent": "#00000000",
        "bar": "#2a2540f0",
        "font": "FiraCode Nerd Font Bold",
        "gap": 8,
    },
}

theme = themes.get(THEME, themes["purple"])

# Theme aliases (for backward compatibility in this config)
purple = theme["primary"]
light_purple = theme["secondary"]
dark_purple = theme["background"]
warn_pink = theme["warn"]
light_pink = theme["accent"]
# Bar border, current-workspace block and focused window border; softer than the accent text colour
highlight = theme.get("highlight", light_pink)
# Softer than the accent so only the clock stays bright on the bar
bar_border = theme.get("bar_border", highlight)
subtext = theme.get("subtext", light_pink)
pill_colour = theme.get("pill", dark_purple)
ok = theme.get("ok")
picom_transparent = theme["transparent"]
bar_background = theme["bar"]
font = theme["font"]
icon_font = font.replace(" Bold", "")
gap = theme["gap"]

#  _  __          _     _           _
# | |/ /___ _   _| |__ (_)_ __   __| |___
# | ' // _ \ | | | '_ \| | '_ \ / _` / __|
# | . \  __/ |_| | |_) | | | | | (_| \__ \
# |_|\_\___|\__, |_.__/|_|_| |_|\__,_|___/
#           |___/
# @formatter:off
keys = [

    Key([mod], "Return",            lazy.spawn(terminal),                     desc="Launch terminal"),
    Key([mod], "Tab",               lazy.next_layout(),                       desc="Toggle between layouts"),
    Key([mod], "q",                 lazy.window.kill(),                       desc="Kill focused window"),
    Key([mod, control], "r",        lazy.restart(),                           desc="Restart Qtile (clean reinit, avoids widget bugs)"),
    Key([mod, control], "q",        lazy.shutdown(),                          desc="Shutdown Qtile"),
    Key([mod], "a",                 lazy.spawn('rofi -show combi'),           desc="Open rofi combi"),
    Key([mod], "d",                 lazy.spawn('rofi -show drun'),            desc="Open rofi drun"),
    Key([alt], "tab",               lazy.spawn('rofi -show window'),          desc="Open rofi windows"),
    Key([mod], "w",                 lazy.spawn(browser),                      desc="Launch default browser"),
    Key([mod, shift], "w",          lazy.spawn('google-chrome-stable'),       desc="Launch google chrome"),
    Key([mod, shift], "f",          lazy.window.toggle_floating(),            desc="Toggle Floating layout"),
    Key([mod, alt], "f",            lazy.window.toggle_maximize(),            desc="Toggle Full-screen layout"),
    Key([mod], "f",                 lazy.window.toggle_fullscreen(),          desc="Toggle Full-screen layout"),
    Key([], "Print",                lazy.spawn('flameshot gui'),              desc="Take a Screenshot"),
    Key([mod], "e",                 lazy.spawn('thunar'),                     desc="Open thunar"),
    Key([mod, shift], "x",          lazy.spawn('xkill'),                      desc="Launch xkill"),
    Key([mod, shift], "p",          lazy.spawn('killall picom'),              desc="turn off picom"),
    Key([mod, shift], "c",          lazy.group['6'].toscreen(),               desc="go to coding group"),
    Key([mod, shift], "a",          _agents_workspace,                        desc="Agentic workspace (herdr + claude)"),
    Key([mod], "v",                 lazy.spawn("env CM_LAUNCHER=rofi clipmenu"), desc="Clipboard history"),
    Key([mod], "p",                 lazy.spawn('picom')),
    Key([mod, alt], "l",            lazy.spawn('lutris')),
    Key([mod, alt], "d",            lazy.spawn('discord')),
    Key([mod], "t",                 lazy.spawn('Telegram')),
    Key([mod, shift], "t",          lazy.spawn('whatsapp-for-linux')),

    # Layout Keybinds
    Key([mod], "Left",              lazy.layout.left(),                       desc="Move focus to left"),
    Key([mod], "Right",             lazy.layout.right(),                      desc="Move focus to right"),
    Key([mod], "Down",              lazy.layout.down(),                       desc="Move focus down"),
    Key([mod], "Up",                lazy.layout.up(),                         desc="Move focus up"),
    Key([mod], "space",             lazy.layout.next(),                       desc="Move window focus to other window"),

    # Move windows between left/right columns or move up/down in current stack.
    Key([mod, shift], "Left",       lazy.layout.shuffle_left(),               desc="Move window to the left"),
    Key([mod, shift], "Right",      lazy.layout.shuffle_right(),              desc="Move window to the right"),
    Key([mod, shift], "Down",       lazy.layout.shuffle_down(),               desc="Move window down"),
    Key([mod, shift], "Up",         lazy.layout.shuffle_up(),                 desc="Move window up"),

    # Grow windows. If current window is on the edge of screen and direction
    # will be to screen edge - window would shrink.
    Key([mod, alt], "Left",         lazy.layout.grow_left(),                  desc="Grow window to the left"),
    Key([mod, alt], "Right",        lazy.layout.grow_right(),                 desc="Grow window to the right"),
    Key([mod, alt], "Down",         lazy.layout.grow_down(),                  desc="Grow window down"),
    Key([mod, alt], "Up",           lazy.layout.grow_up(),                    desc="Grow window up"),
    Key([mod, control], "f",        lazy.layout.normalize(),                  desc="Reset all window sizes"),

    # Toggle between monitors
    Key([mod], "x",                 lazy.to_screen(0),                        desc='Keyboard focus to monitor 1'),
    Key([mod], "z",                 lazy.to_screen(2),                        desc='Keyboard focus to monitor 2'),
    Key([mod], "c",                 lazy.to_screen(1),                        desc='Keyboard focus to monitor 3'),

    # Notifications
    Key([mod, alt], "n",            _toggle_notifications,                    desc='Toggle notifications'),
    Key([mod], "n",                 lazy.spawn("dunstctl close-all"),         desc='Toggle notifications'),

    # Keyboard Layouts
    Key([mod], "l",                 lazy.spawn("setxkbmap -layout us"),
                                    lazy.spawn(_xmodmap_cmd),                desc='Toggle us layout'),
    Key([control], "Tab",           lazy.widget["keyboardlayout"].next_keyboard(),
                                    lazy.spawn(_xmodmap_cmd),                desc='Cycle through keyboard layouts'),
    # Power options
    Key([mod], "0",                 lazy.spawn("xfce4-session-logout"),       desc='poweroff settings'),

    # Code Editors
    KeyChord([mod, shift], "o", [
        Key([], "i",                lazy.spawn('idea'),     lazy.group['6'].toscreen()),
        Key([], "p",                lazy.spawn('pycharm'),  lazy.group['6'].toscreen()),
        Key([], "w",                lazy.spawn('webstorm'), lazy.group['6'].toscreen()),
    ]),
    KeyChord([mod], "o", [
        Key([], "i",                lazy.spawn('codeopen -m rofi -t idea'),     lazy.group['6'].toscreen()),
        Key([], "p",                lazy.spawn('codeopen -m rofi -t pycharm'),  lazy.group['6'].toscreen()),
        Key([], "w",                lazy.spawn('codeopen -m rofi -t webstorm'), lazy.group['6'].toscreen()),
    ]),

    # Music and audio related keybinds
    Key([mod, shift], "m",             lazy.group['scratchpad'].dropdown_toggle('pavucontrol')),
    Key([mod], "m",                    lazy.group['scratchpad'].dropdown_toggle('spotify')),
    Key([mod, control], "m",           lazy.group['scratchpad'].dropdown_toggle('spt')),
    Key([mod, alt, control], "m",      lazy.spawn('stremio'), lazy.group['8'].toscreen()),
    Key([mod], "comma",                _player("previous")),
    Key([mod], "period",               _player("next")),
    Key([mod], "slash",                _player("play-pause")),
    Key([control], "XF86AudioMute",    _player("next")),
    Key([], "XF86AudioMute",           lazy.spawn("playerctl -p spotify play-pause")),
    Key([], "XF86AudioRaiseVolume",    lazy.spawn("playerctl -p spotify volume 0.05+")),
    Key([], "XF86AudioLowerVolume",    lazy.spawn("playerctl -p spotify volume 0.05-")),
    Key([], "XF86AudioPlay",           _player("play-pause")),
    Key([], "XF86AudioPause",          _player("play-pause")),
    Key([], "XF86AudioStop",           _player("stop")),
    Key([], "XF86AudioNext",           _player("next")),
    Key([], "XF86AudioPrev",           _player("previous")),
    Key([mod, control, alt], "comma",  _vol("-5%")),
    Key([mod, control, alt], "period", _vol("+5%")),
    Key([mod, control, alt], "slash",  _vol("100%")),
    Key([mod], "XF86AudioLowerVolume", _vol("-5%")),
    Key([mod], "XF86AudioRaiseVolume", _vol("+5%")),
    Key([mod], "XF86AudioMute",        _player("play-pause")),
    Key([mod, alt], "XF86AudioMute",   lazy.spawn('reload-headphones')),

    # Toggle between split and unsplit sides of stack.
    # Split = all windows displayed
    # Unsplit = 1 window displayed, like Max layout, but still with
    # multiple stack panes
    Key([mod, shift], "Return",           lazy.layout.toggle_split()),

]

if backlight:
    keys.extend([
        Key([], "XF86MonBrightnessUp",   lazy.spawn("brightnessctl set 5%+"),                desc="Brightness up"),
        Key([], "XF86MonBrightnessDown", lazy.spawn("brightnessctl --min-value=1 set 5%-"),  desc="Brightness down"),
    ])
# @formatter:on
#   ____
#  / ___|_ __ ___  _   _ _ __  ___
# | |  _| '__/ _ \| | | | '_ \/ __|
# | |_| | | | (_) | |_| | |_) \__ \
#  \____|_|  \___/ \__,_| .__/|___/
#                       |_|

groups = [
    Group('1', label='󰈹', matches=[Match(wm_class='floorp')], layout="columns"),
    Group('2', label='󰲢', layout="columns"),
    Group('3', label='󰲤', layout="columns"),
    Group('4', label='󰲦', layout="columns"),
    Group('5', label='󰛄', layout="columns", matches=[Match(wm_class="agents")]),
    Group('6', label='󰅩', layout="stack", matches=[
        Match(wm_class="jetbrains-idea"),
        Match(wm_class="jetbrains-webstorm"),
        Match(wm_class="jetbrains-pycharm"),
    ]),
    Group('7', label='󰊴', layout="max", matches=[
        Match(wm_class="steam"),
        Match(wm_class="net.lutris.Lutris"),
        Match(wm_class="battle.net.exe"),
        Match(wm_class="steam_app_default", title="Battle.net"),
        Match(wm_class="hearthstone.exe"),
        Match(wm_class="hearthstonedecktracker.exe"),
    ]),
    Group('8', label='󰿎', layout="columns", matches=[
        Match(wm_class="netflix"),
        Match(wm_class="stremio"),
    ]),
    Group('9', label='󰭹', layout="columns", matches=[
        Match(wm_class="Telegram"),
        Match(wm_class="discord"),
        Match(wm_class="whatsapp-for-linux"),
    ]),
]

for i in groups:
    keys.extend([
        # mod + letter of group = switch to group
        Key([mod], i.name, lazy.group[i.name].toscreen(),
            desc="Switch to group{}".format(i.name)),
        # Or, use below if you prefer not to switch to that group.
        # mod + control + letter of group = move focused window to group.
        Key([mod, control], i.name, lazy.window.togroup(i.name),
            desc="move focused window to group{}".format(i.name)),
        Key([mod, shift], i.name, lazy.window.togroup(i.name), lazy.group[i.name].toscreen(),
            desc="move focused window and screen to group{}".format(i.name)),
    ])

# Append ScratchPad to groups list
groups.append(
    ScratchPad("scratchpad", [
        # define a drop down terminal.
        DropDown("term", terminal, y=0.13, x=0.17, opacity=1, height=0.9, width=0.65),
        DropDown("spt", terminal + " -e spt", y=0.13, x=0.17, opacity=0.75, height=0.7, width=0.65),
        DropDown("spotify", "spotify", y=0.13, x=0.17, opacity=1, height=0.7, width=0.65),
        DropDown("steam", "steam", y=0.13, x=0.17, opacity=1, height=0.7, width=0.65),
        DropDown("pavucontrol", "pavucontrol", y=0.13, x=0.17, opacity=1, height=0.7, width=0.65),
    ]),
)

#  _                            _
# | |    __ _ _   _  ___  _   _| |_ ___
# | |   / _` | | | |/ _ \| | | | __/ __|
# | |__| (_| | |_| | (_) | |_| | |_\__ \
# |_____\__,_|\__, |\___/ \__,_|\__|___/
#             |___/

default_layout_settings = dict(
    border_focus=highlight,
    border_normal=bar_border,
    border_width=2,
)

layouts = [
    layout.Columns(
        **default_layout_settings,
        margin=gap or 6,
        border_on_single=True,
    ),
    layout.Stack(
        **default_layout_settings,
        margin=gap or 6,
        num_stacks=1,
    ),
    layout.MonadWide(
        **default_layout_settings
    ),
    # Used by group 7 (games)
    layout.Max(
        **default_layout_settings,
        margin=gap or 6,
    ),
]

# __        ___     _            _
# \ \      / (_) __| | __ _  ___| |_ ___
#  \ \ /\ / /| |/ _` |/ _` |/ _ \ __/ __|
#   \ V  V / | | (_| | (_| |  __/ |_\__ \
#    \_/\_/  |_|\__,_|\__, |\___|\__|___/
#                     |___/

widget_defaults = dict(
    font=font,
    fontsize=14,
    padding=10,
)

# The bar window is transparent; every widget draws its slice of one rounded, bordered shape
_bar_shape = RectDecoration(colour=bar_background, radius=10, filled=True, line_width=2, line_colour=bar_border,
                            group=True)

decoration_group = {
    "decorations": [_bar_shape],
    "decoration_width": 0,
    "decoration_height": 0,
}


def _pill(radius):
    # Not grouped: a second group decoration would split the bar shape around the pill
    return {
        **decoration_group,
        "decorations": [_bar_shape, RectDecoration(colour=pill_colour, radius=radius, filled=True, padding_y=7)],
    }


def _wrap_warn(text):
    return '<span foreground="{}">{}</span>'.format(warn_pink, text)


def _wrap_ok(text):
    return '<span foreground="{}">{}</span>'.format(ok, text)


def _get_notification_icon():
    try:
        result = subprocess.run(
            ["dunstctl", "is-paused"],
            capture_output=True, text=True, timeout=2,
        )
        paused = result.stdout.strip().lower() == "true"
    except (subprocess.TimeoutExpired, FileNotFoundError):
        paused = False
    if paused:
        return _wrap_warn(" ")
    return " "


def notification_widget():
    return qtile_extras_widget.GenPollText(
        **decoration_group,
        name="notifications",
        foreground=purple,
        padding=14,
        markup=True,
        func=_get_notification_icon,
        fmt="{}",
        update_interval=2,
        mouse_callbacks={
            mouse_left: lazy.spawn("dunstctl history-pop"),
            mouse_middle: _toggle_notifications,
            mouse_right: lazy.spawn("dunstctl close-all")
        }
    )


def _battery_icon(pct, status=None):
    if status == "charging":
        return _wrap_ok('󰂄')
    if status == "full":
        return _wrap_ok('󱊣')
    if pct is None:
        return _wrap_warn('󰂑')
    if pct > 75:
        return '󱊣'
    if pct > 25:
        return '󱊢'
    if pct > 10:
        return _wrap_warn('󱊡')
    return _wrap_warn('󰂎')


def _get_headset_battery():
    try:
        result = subprocess.run(
            ["headsetcontrol", "-b", "-o", "json"],
            capture_output=True, text=True, timeout=2,
        )
        devices = json.loads(result.stdout).get("devices") or []
        battery = devices[0].get("battery", {}) if devices else {}
        status = battery.get("status")
        if status not in ("BATTERY_AVAILABLE", "BATTERY_CHARGING"):
            return _wrap_warn('󰂲')  # headset off or dongle unplugged
        level = battery.get("level", -1)
        pct = level if level >= 0 else None
        return _battery_icon(pct, "charging" if status == "BATTERY_CHARGING" else None)
    except Exception:
        return _wrap_warn('')


def _battery_widget(name, func, update_interval=30, **style):
    return qtile_extras_widget.GenPollText(
        **decoration_group,
        **(style or dict(font=icon_font, fontsize=17)),
        name=name,
        foreground=subtext,
        markup=True,
        update_interval=update_interval,
        func=func,
        fmt='{}',
        mouse_callbacks={mouse_left: lazy.widget[name].function(lambda w: w.update(w.poll()))},
    )


def headset_battery():
    return _battery_widget("headset_battery", _get_headset_battery)



_LOGITECH_MOUSE_MODEL = "G502 X"


def _read_sysfs(path):
    try:
        with open(path) as f:
            return f.read().strip()
    except OSError:
        return None


def _logitech_mouse_state():
    # hidpp_battery_N is renumbered on reconnect, and the wired (USB cable) and
    # wireless (receiver) links can each expose their own node, so scan them all.
    # On disconnect the kernel keeps the node but sets status=Unknown.
    best = None
    try:
        entries = os.listdir(_POWER_SUPPLY_DIR)
    except OSError:
        return None
    for entry in entries:
        if not entry.startswith("hidpp_battery_"):
            continue
        path = os.path.join(_POWER_SUPPLY_DIR, entry)
        if _LOGITECH_MOUSE_MODEL not in (_read_sysfs(os.path.join(path, "model_name")) or ""):
            continue
        status = _read_sysfs(os.path.join(path, "status")) or "Unknown"
        capacity = _read_sysfs(os.path.join(path, "capacity"))
        state = {
            "status": status,
            "capacity": int(capacity) if capacity and capacity.isdigit() else None,
            "connected": status != "Unknown",
        }
        if best is None or (state["connected"] and not best["connected"]) or status == "Charging":
            best = state
    return best


def get_logitech_mouse_battery():
    try:
        state = _logitech_mouse_state()
        if state is None:
            return _wrap_warn('󰍾')  # no receiver / device node
        if not state["connected"]:
            return _wrap_warn('󰂲')  # off, asleep or out of range
        return _battery_icon(state["capacity"], state["status"].lower())
    except Exception:
        return _wrap_warn(' ')


def mouse_battery():
    return _battery_widget("mouse_battery", get_logitech_mouse_battery, update_interval=5)


# Bold bar text with a slightly larger icon, for widgets that show a value next to an icon
def _bar_icon(icon):
    return '<span font_family="{}" size="larger">{}</span>'.format(icon_font, icon)


_LOW_BATTERY = 15
_low_battery_notified = False


def _get_laptop_battery():
    global _low_battery_notified
    path = os.path.join(_POWER_SUPPLY_DIR, laptop_battery)
    capacity = _read_sysfs(os.path.join(path, "capacity"))
    status = (_read_sysfs(os.path.join(path, "status")) or "Unknown").lower()
    pct = int(capacity) if capacity and capacity.isdigit() else None
    if status == "discharging" and pct is not None and pct < _LOW_BATTERY:
        if not _low_battery_notified:
            subprocess.Popen(["notify-send", "-u", "critical", "Low battery", "{}% remaining".format(pct)])
            _low_battery_notified = True
    else:
        _low_battery_notified = False
    icon = _bar_icon(_battery_icon(pct, status))
    return icon if pct is None else icon + " {}%".format(pct)


def laptop_battery_widget():
    return _battery_widget("laptop_battery", _get_laptop_battery, font=font, fontsize=14)


def _get_brightness():
    path = os.path.join(_BACKLIGHT_DIR, backlight)
    try:
        now = int(_read_sysfs(os.path.join(path, "brightness")))
        peak = int(_read_sysfs(os.path.join(path, "max_brightness")))
        return "{}%".format(round(100 * now / peak))
    except (TypeError, ValueError, ZeroDivisionError):
        return _wrap_warn('')


def brightness_widget():
    return qtile_extras_widget.GenPollText(
        **decoration_group,
        name="brightness",
        foreground=subtext,
        markup=True,
        update_interval=1,
        func=_get_brightness,
        mouse_callbacks={
            scroll_up: lazy.spawn("brightnessctl set 5%+"),
            scroll_down: lazy.spawn("brightnessctl --min-value=1 set 5%-"),
        },
    )


_SINK = "@DEFAULT_AUDIO_SINK@"


def _get_volume():
    try:
        out = subprocess.run(["wpctl", "get-volume", _SINK], capture_output=True, text=True, timeout=2).stdout
        pct = round(float(out.split()[1]) * 100)
    except (subprocess.TimeoutExpired, FileNotFoundError, IndexError, ValueError):
        return _wrap_warn('󰖁')
    if "[MUTED]" in out:
        return _wrap_warn(_bar_icon('󰝟')) + " {}%".format(pct)
    icon = '󰕿' if pct < 34 else '󰖀' if pct < 67 else '󰕾'
    return _bar_icon(icon) + " {}%".format(pct)


def _volume_action(*args):
    @lazy.function
    def _act(qtile):
        subprocess.run(["wpctl", *args], check=False, timeout=2)
        volume = qtile.widgets_map.get("volume")
        if volume is not None:
            volume.force_update()
    return _act


def volume_widget():
    return qtile_extras_widget.GenPollText(
        **decoration_group,
        name="volume",
        foreground=subtext,
        markup=True,
        update_interval=5,
        func=_get_volume,
        mouse_callbacks={
            mouse_left: lazy.group['scratchpad'].dropdown_toggle('pavucontrol'),
            mouse_middle: _volume_action("set-mute", _SINK, "toggle"),
            scroll_up: _volume_action("set-volume", "-l", "1.0", _SINK, "5%+"),
            scroll_down: _volume_action("set-volume", _SINK, "5%-"),
        },
    )


class _SpotifyWidget(qtile_extras_widget.Mpris2):
    # Paused and stopped both render as empty text; the icon and end cap of the pill follow it
    def __init__(self, siblings, **config):
        super().__init__(**config)
        self._siblings = siblings

    def update(self, text):
        super().update(text)
        for sibling, shown_text in self._siblings:
            sibling.update(shown_text if text else "")


def spotify_widgets():
    icon_text = _wrap_ok('')
    icon = qtile_extras_widget.TextBox(
        **_pill([6, 0, 0, 6]),
        font=icon_font,
        padding=14,
        text="",
        foreground=purple,
        mouse_callbacks={mouse_left: lazy.spawn("spotify")},
    )
    # Ugly workaround because the management of the prefix and suffix text for Mpris2 widget is very poor, and if
    # you have the scrolling text on, it scrolls to the full width of the widget which looks ugly with any decorations
    end_cap = qtile_extras_widget.TextBox(**_pill([0, 6, 6, 0]), text="", padding=1)
    player = _SpotifyWidget(
        [(icon, icon_text), (end_cap, " ")],
        **_pill(0),
        name='spotify',
        foreground=light_pink,
        objname='org.mpris.MediaPlayer2.spotify',
        format='{xesam:title} - {xesam:artist}',
        width=160 if is_laptop else 230,
        scroll_interval=0.05,
        stopped_text='',
        paused_text='',
    )
    return [icon, player, end_cap]


def widget_icon(icon: str):
    return qtile_extras_widget.TextBox(
        **decoration_group,
        font=icon_font,
        text=icon,
        foreground=purple,
    )


def tray_drawer():
    return qtile_extras_widget.WidgetBox(
        **decoration_group,
        font=icon_font,
        foreground=purple,
        text_closed="\uf053",
        text_open="\uf054",
        widgets=[qtile_extras_widget.Systray(**decoration_group)],
    )


def keyboard_layout():
    return qtile_extras_widget.KeyboardLayout(
        **decoration_group,
        name="keyboardlayout",
        foreground=subtext,
        configured_keyboards=['us', 'rs latin', 'rs']
    )


def ram_memory():
    return qtile_extras_widget.Memory(
        **decoration_group,
        width=80,
        foreground=subtext,
        measure_mem='G',
        format='{MemUsed:.0f}{mm}/{MemTotal:.0f}{mm}',
        mouse_callbacks={mouse_left: lazy.spawn(terminal + ' -e htop')},
    )


def check_package_updates():
    return qtile_extras_widget.CheckUpdates(
        **decoration_group,
        update_interval=1800,
        distro="Arch_checkupdates",
        display_format="{updates} ",
        no_update_string=_wrap_ok('󰸞'),
        # Re-layouts (e.g. screen reconfigures on the laptop) reset the text to foreground, so make it the update colour
        foreground=warn_pink,
        colour_have_updates=warn_pink,
        colour_no_updates=subtext,
        mouse_callbacks={mouse_left: lazy.spawn(terminal + ' -e yay -Syu')},
    )


def _clock_icon(icon):
    return '<span font_family="{}" weight="normal" foreground="{}">{}</span>'.format(icon_font, purple, icon)


def datetime_widget():
    # One widget with inline icons, so the bar still redraws a single clock per second
    return qtile_extras_widget.Clock(
        **decoration_group,
        format=_clock_icon("\U000F00ED") + "  %a %e %B  " + _clock_icon("\U000F0150") + "  %T",
        foreground=light_pink,
    )


def thermal_sensor():
    return qtile_extras_widget.ThermalZone(
        **decoration_group,
        fgcolor_normal=subtext,
        high=60,
        crit=85,
        format='{temp}°C',
        format_crit='{temp}°C  ',
        fgcolor_crit=warn_pink,
    )


def spacer(spacer_width=bar.STRETCH):
    return qtile_extras_widget.Spacer(**decoration_group, length=spacer_width)


def divider():
    return qtile_extras_widget.Sep(**decoration_group, linewidth=1, size_percent=40, padding=8, foreground=light_purple)


def cpu_widget():
    return qtile_extras_widget.CPU(
        **decoration_group,
        format='{load_percent}%',
        foreground=subtext,
    )


def groupbox_widget():
    return qtile_extras_widget.GroupBox2(
        **decoration_group,
        # Propo gives icons their real width, so the highlight box is centered around them
        font=font.replace("Nerd Font", "Nerd Font Propo"),
        fontsize=16,
        padding_x=10,
        margin_x=3,
        margin_y=6,
        rules=[
            # when(urgent=True) is never checked by GroupBoxRule._match, so test it directly
            GroupBoxRule(text_colour=warn_pink).when(func=lambda rule, box: box.urgent),
            GroupBoxRule(block_colour=purple, block_corner_radius=6, text_colour=bar_background[:7],
                         visible=True).when(screen=GroupBoxRule.SCREEN_THIS),
            GroupBoxRule(block_colour=light_purple, block_corner_radius=6, text_colour=subtext,
                         visible=True).when(screen=GroupBoxRule.SCREEN_OTHER),
            GroupBoxRule(text_colour=subtext, visible=True).when(occupied=True),
            GroupBoxRule(visible=False),
        ],
    )


#  ____
# / ___|  ___ _ __ ___  ___ _ __  ___
# \___ \ / __| '__/ _ \/ _ \ '_ \/ __|
#  ___) | (__| | |  __/  __/ | | \__ \
# |____/ \___|_|  \___|\___|_| |_|___/


def _make_shared_widgets():
    shared = {
        "datetime_widget": datetime_widget(),
        "notification_widget": notification_widget(),
        "keyboard_layout": keyboard_layout(),
        "ram_memory": ram_memory(),
        "cpu_widget": cpu_widget(),
        "thermal_sensor": thermal_sensor(),
        "volume": volume_widget(),
    }
    if is_laptop:
        shared["laptop_battery"] = laptop_battery_widget()
        if backlight:
            shared["brightness"] = brightness_widget()
    else:
        shared["headset_battery"] = headset_battery()
        shared["mouse_battery"] = mouse_battery()
    return shared


def device_widgets(shared):
    if not is_laptop:
        return [
            widget_icon('󰋋'),
            shared["headset_battery"],
            widget_icon('󰍽'),
            shared["mouse_battery"],
        ]
    widgets = [shared["laptop_battery"]]
    if "brightness" in shared:
        widgets += [widget_icon('󰃠'), shared["brightness"]]
    return widgets


def screen_widgets(shared, primary=False):
    widgets = [
        spacer(12),
        groupbox_widget(),
        divider(),
        *device_widgets(shared),
        divider(),
        shared["volume"],
        spacer(4),
        *spotify_widgets(),
        spacer(),
        shared["datetime_widget"],
        spacer(),
        shared["notification_widget"],
        divider(),
        widget_icon(''),
        shared["keyboard_layout"],
    ]
    system_stats = [
        divider(),
        widget_icon(' '),
        shared["ram_memory"],
        divider(),
        widget_icon(''),
        shared["cpu_widget"],
        # The laptop shows the temperature right after the CPU load, without its own icon
        *([] if is_laptop else [widget_icon('')]),
        shared["thermal_sensor"],
    ]
    if primary:
        # The desktop shows system stats on the side monitors; the laptop usually has only this bar
        if is_laptop:
            widgets.extend(system_stats)
        widgets.extend([
            divider(),
            widget_icon(''),
            check_package_updates(),
            divider(),
            tray_drawer(),
            spacer(12),
        ])
        return widgets
    return widgets + system_stats + [spacer(12)]


_screens = []
_shared_widgets = {}


# One bar per connected monitor; Qtile calls this again whenever monitors are added or removed.
# Existing screens are reused: Qtile only tears down old screens whose geometry changed, so
# rebuilding them would stack duplicate bars (and crash the second Systray)
def generate_screens(outputs):
    if not _shared_widgets:
        _shared_widgets.update(_make_shared_widgets())
    count = max(len(outputs), 1)
    while len(_screens) < count:
        primary = not _screens
        _screens.append(Screen(top=bar.Bar(screen_widgets(_shared_widgets, primary=primary), 36,
                                           background="#00000000",
                                           margin=[gap - 3, gap, 0, gap] if gap else 0)))
    del _screens[count:]
    return list(_screens)

#  __  __
# |  \/  | ___  _   _ ___  ___
# | |\/| |/ _ \| | | / __|/ _ \
# | |  | | (_) | |_| \__ \  __/
# |_|  |_|\___/ \__,_|___/\___|

# Drag floating layouts.
mouse = [
    Drag([mod], mouse_middle, lazy.window.set_position_floating(),
         start=lazy.window.get_position()),
    Drag([mod], mouse_right, lazy.window.set_size_floating(),
         start=lazy.window.get_size()),
]

#  _   _             _
# | | | | ___   ___ | | _____
# | |_| |/ _ \ / _ \| |/ / __|
# |  _  | (_) | (_) |   <\__ \
# |_| |_|\___/ \___/|_|\_\___/

# Floated, sized (fraction of the screen) and centered when they open
_battle_net = Match(wm_class="steam_app_default", title="Battle.net")  # Battle.net through Lutris/Proton
_centered_floats = [
    (Match(wm_class="corectrl"), (0.6, 0.75)),
    (Match(wm_class="battle.net.exe"), (0.7, 0.8)),
    (_battle_net, (0.7, 0.8)),
]

floating_layout = layout.Floating(
    float_rules=[
        # Run the utility of `xprop` to see the wm class and name of an X client.
        *layout.Floating.default_float_rules,
        Match(wm_class="spotify"),
        Match(wm_class="nitrogen"),
        Match(wm_class="pavucontrol"),
        Match(wm_class="steam"),
        Match(wm_class="net.lutris.Lutris"),
        Match(wm_class="battle.net.exe"),
        Match(wm_class="hearthstonedecktracker.exe"),
        *[match for match, _ in _centered_floats],
        Match(wm_class="transmission-qt"),
        Match(wm_class="zoom"),
        Match(wm_class="confirmreset"),  # gitk
        Match(wm_class="makebranch"),  # gitk
        Match(wm_class="maketag"),  # gitk
        Match(wm_class="ssh-askpass"),  # ssh-askpass
        Match(title="branchdialog"),  # gitk
        Match(title="pinentry"),  # GPG key password entry
    ], **default_layout_settings)
# When using the Wayland backend, this can be used to configure input devices.
wl_input_rules = None
bring_front_click = "floating_only"
floats_kept_above = False
auto_fullscreen = True
follow_mouse_focus = False
cursor_warp = False
focus_on_window_activation = "never"
# Laptop monitors come and go; the desktop keeps its fixed 3-monitor bars
reconfigure_screens = is_laptop
auto_minimize = False
wmname = "LG3D"

# wm_class -> (width, height) as a fraction of the screen
@hook.subscribe.client_managed
def _center_floats(client):
    size = next((s for match, s in _centered_floats if match.compare(client)), None)
    if size is None or not client.floating:
        return
    # the window may land on a group that isn't visible yet (e.g. group 7)
    screen = (client.group and client.group.screen) or qtile.current_screen
    w, h = int(screen.width * size[0]), int(screen.height * size[1])
    client.set_size_floating(w, h)
    client.set_position_floating(screen.x + (screen.width - w) // 2, screen.y + (screen.height - h) // 2)

#  ____  _             _
# / ___|| |_ __ _ _ __| |_ _   _ _ __
# \___ \| __/ _` | '__| __| | | | '_ \
#  ___) | || (_| | |  | |_| |_| | |_) |
# |____/ \__\__,_|_|   \__|\__,_| .__/
#                               |_|

@hook.subscribe.startup_once
def autostart():
    home = os.path.expanduser('~/.config/qtile/autostart.sh')
    subprocess.Popen([home])


# A restart restores the old session's group labels; put the configured ones back
@hook.subscribe.startup
def _restore_group_labels():
    for group in groups:
        if group.name in qtile.groups_map:
            qtile.groups_map[group.name].label = group.label
    for screen in qtile.screens:
        if screen.top:
            screen.top.draw()
