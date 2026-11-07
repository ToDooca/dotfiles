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


#   ____      _
#  / ___|___ | | ___  _ __ ___
# | |   / _ \| |/ _ \| '__/ __|
# | |__| (_) | | (_) | |  \__ \
#  \____\___/|_|\___/|_|  |___/
#

THEME = os.getenv("QTILE_THEME", "purple")

themes = {
    "purple": {
        "primary": "#827397",
        "secondary": "#4d4c7d",
        "background": "#363062",
        "warn": "#ff5677",
        "accent": "#e9d5da",
        "ok": "#1ab96d",
        "transparent": "#00000000",
    },
}

theme = themes.get(THEME, themes["purple"])

# Theme aliases (for backward compatibility in this config)
purple = theme["primary"]
light_purple = theme["secondary"]
dark_purple = theme["background"]
warn_pink = theme["warn"]
light_pink = theme["accent"]
ok = theme.get("ok")
picom_transparent = theme["transparent"]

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
    Key([mod], "n",                 lazy.layout.normalize(),                  desc="Reset all window sizes"),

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
# @formatter:on
#   ____
#  / ___|_ __ ___  _   _ _ __  ___
# | |  _| '__/ _ \| | | | '_ \/ __|
# | |_| | | | (_) | |_| | |_) \__ \
#  \____|_|  \___/ \__,_| .__/|___/
#                       |_|

groups = [
    Group('1', matches=[Match(wm_class='floorp')], layout="columns"),
    Group('2', layout="columns"),
    Group('3', layout="columns"),
    Group('4', layout="columns"),
    Group('5', layout="columns"),
    Group('6', layout="stack", matches=[
        Match(wm_class="jetbrains-idea"),
        Match(wm_class="jetbrains-webstorm"),
        Match(wm_class="jetbrains-pycharm"),
    ]),
    Group('7', layout="max", matches=[
        Match(wm_class="steam"),
        Match(wm_class="net.lutris.Lutris"),
        Match(wm_class="battle.net.exe"),
        Match(wm_class="hearthstone.exe"),
        Match(wm_class="hearthstonedecktracker.exe"),
    ]),
    Group('8', layout="columns", matches=[
        Match(wm_class="netflix"),
        Match(wm_class="stremio"),
    ]),
    Group('9', layout="columns", matches=[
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
    border_focus=light_pink,
    border_normal=light_purple,
    border_width=2,
)

layouts = [
    layout.Columns(
        **default_layout_settings,
        margin=6,
        border_on_single=True,
    ),
    layout.Stack(
        **default_layout_settings,
        margin=6,
        num_stacks=1,
    ),
    layout.MonadWide(
        **default_layout_settings
    )
]

# __        ___     _            _
# \ \      / (_) __| | __ _  ___| |_ ___
#  \ \ /\ / /| |/ _` |/ _` |/ _ \ __/ __|
#   \ V  V / | | (_| | (_| |  __/ |_\__ \
#    \_/\_/  |_|\__,_|\__, |\___|\__|___/
#                     |___/

widget_defaults = dict(
    font="Fira Code Bold",
    fontsize=14,
    padding=10,
)

decoration_group = {
    "decorations": [
        RectDecoration(colour=dark_purple, radius=9, filled=True, padding_y=4, group=True)
    ],
    "decoration_width": 0,
    "decoration_height": 0,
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


def _battery_widget(name, func, update_interval=30):
    return qtile_extras_widget.GenPollText(
        **decoration_group,
        name=name,
        foreground=light_pink,
        font='Fira Code',
        fontsize=17,
        markup=True,
        update_interval=update_interval,
        func=func,
        fmt='{}',
        mouse_callbacks={mouse_left: lazy.widget[name].function(lambda w: w.update(w.poll()))},
    )


def headset_battery():
    return _battery_widget("headset_battery", _get_headset_battery)



_POWER_SUPPLY_DIR = "/sys/class/power_supply"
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


def spotify_icon():
    return qtile_extras_widget.TextBox(
        **decoration_group,
        font='Fira Code',
        padding=14,
        text=_wrap_ok(''),
        foreground=purple,
        mouse_callbacks={mouse_left: lazy.spawn("spotify")},
    )


def spotify_widget():
    return qtile_extras_widget.Mpris2(
        **decoration_group,
        name='spotify',
        foreground=light_pink,
        objname='org.mpris.MediaPlayer2.spotify',
        format='{xesam:title} - {xesam:artist}',
        width=230,
        scroll_interval=0.05,
        stopped_text='',
        paused_text='',
    )


def spotify_trailing_pad():
    # Ugly workaround because the management of the prefix and suffix text for Mpris2 widget is very poor, and if
    # you have the scrolling text on, it scrolls to the full width of the widget which looks ugly with any decorations
    return qtile_extras_widget.TextBox(**decoration_group, text=' ', padding=1)


def widget_icon(icon: str):
    return qtile_extras_widget.TextBox(
        **decoration_group,
        font='Fira Code',
        text=icon,
        foreground=purple,
    )


def keyboard_layout():
    return qtile_extras_widget.KeyboardLayout(
        **decoration_group,
        name="keyboardlayout",
        foreground=light_pink,
        configured_keyboards=['us', 'rs latin', 'rs']
    )


def ram_memory():
    return qtile_extras_widget.Memory(
        **decoration_group,
        width=80,
        foreground=light_pink,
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
        colour_have_updates=warn_pink,
        colour_no_updates=light_pink,
        mouse_callbacks={mouse_left: lazy.spawn(terminal + ' -e yay -Syu')},
    )


def datetime_widget():
    return qtile_extras_widget.Clock(
        **decoration_group,
        format="%a %e %B – %T",
        foreground=light_pink,
    )


def thermal_sensor():
    return qtile_extras_widget.ThermalZone(
        **decoration_group,
        fgcolor_normal=light_pink,
        high=60,
        crit=85,
        format='{temp}°C',
        format_crit='{temp}°C  ',
        fgcolor_crit=warn_pink,
    )


def spacer(spacer_width: int):
    return widget.Spacer(
        length=spacer_width
    )


def cpu_widget():
    return qtile_extras_widget.CPU(
        **decoration_group,
        format='{load_percent}%',
        foreground=light_pink,
    )


def groupbox_widget():
    return qtile_extras_widget.GroupBox(
        **decoration_group,
        fontsize=14,
        margin_y=3,
        margin_x=5,
        padding_y=1,
        padding_x=5,
        borderwidth=1.1,
        urgent_border=warn_pink,
        urgent_text=warn_pink,
        inactive=purple,
        active=light_pink,
        this_current_screen_border=light_pink,
        this_screen_border=light_pink,
        other_current_screen_border=purple,
        other_screen_border=purple,
        disable_drag=True,
    )


#  ____
# / ___|  ___ _ __ ___  ___ _ __  ___
# \___ \ / __| '__/ _ \/ _ \ '_ \/ __|
#  ___) | (__| | |  __/  __/ | | \__ \
# |____/ \___|_|  \___|\___|_| |_|___/


_shared_widgets = {
    "headset_battery": headset_battery(),
    "mouse_battery": mouse_battery(),
    "datetime_widget": datetime_widget(),
    "notification_widget": notification_widget(),
    "keyboard_layout": keyboard_layout(),
    "ram_memory": ram_memory(),
    "cpu_widget": cpu_widget(),
    "thermal_sensor": thermal_sensor(),
}


def screen_widgets(primary=False):
    widgets = [
        spacer(7),
        groupbox_widget(),
        spacer(3),
        widget_icon('󰋋'),
        _shared_widgets["headset_battery"],
        widget_icon('󰍽'),
        _shared_widgets["mouse_battery"],
        spacer(3),
        spotify_icon(),
        spotify_widget(),
        spotify_trailing_pad(),
        spacer(3),
        widget.Spacer(),
        widget_icon('󰃰'),
        _shared_widgets["datetime_widget"],
        widget.Spacer(),
        _shared_widgets["notification_widget"],
        spacer(3),
        widget_icon(''),
        _shared_widgets["keyboard_layout"],
    ]
    if primary:
        widgets.extend([
            spacer(3),
            widget_icon(''),
            check_package_updates(),
            spacer(3),
            qtile_extras_widget.Systray(),
            spacer(7),
        ])
        return widgets
    return widgets + [
        spacer(3),
        widget_icon(' '),
        _shared_widgets["ram_memory"],
        spacer(3),
        widget_icon(''),
        _shared_widgets["cpu_widget"],
        widget_icon(''),
        _shared_widgets["thermal_sensor"],
        spacer(7),
    ]


# Change `range(3)` to `range(2)` for a two-monitor setup.
screens = [
    Screen(top=bar.Bar(screen_widgets(primary=(i == 0)), 38, background=picom_transparent))
    for i in range(3)
]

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
reconfigure_screens = False
auto_minimize = False
wmname = "LG3D"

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
