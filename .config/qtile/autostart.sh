#!/bin/sh
xmodmap ~/.Xmodmap
picom -b &
nitrogen --restore
xfce4-power-manager --daemon
# clipboard history for mod+v
pgrep -f 'bin/clipmenud' >/dev/null || clipmenud &  # a bash script, so -x never matches
