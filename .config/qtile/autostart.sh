#!/bin/sh
xmodmap ~/.Xmodmap
picom -b &
nitrogen --restore
xfce4-power-manager --daemon
# clipboard history for mod+v, night light (toggle with mod+ctrl+n)
pgrep -x clipmenud >/dev/null || clipmenud &
pgrep -x redshift >/dev/null || redshift &
