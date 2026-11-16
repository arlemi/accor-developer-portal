#!/bin/bash
# usage: shoot.sh url out.png
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --disable-gpu --hide-scrollbars --blink-settings=preferredColorScheme=1 --window-size=1440,1000 --timeout=12000 --screenshot="$2" "$1" >/dev/null 2>&1 &
P=$!
for i in $(seq 1 40); do kill -0 $P 2>/dev/null || break; sleep 1; done
kill $P 2>/dev/null
