#!/bin/bash
# Regenerate ../fig2_method_ladder.svg and render ../fig2_method_ladder.png (2100 px wide) with
# headless Chrome (cairosvg misplaces inline <tspan> italics).
F=$(cd "$(dirname "$0")" && pwd)
OUT=$(cd "$F/.." && pwd)
S=$(mktemp -d)
python3 -I "$F/gen_fig2_ladder.py" || exit 1
W=$(grep -o 'viewBox="0 0 [0-9]* [0-9]*' "$OUT/fig2_method_ladder.svg" | head -1 | awk '{print $3}')
H=$(grep -o 'viewBox="0 0 [0-9]* [0-9]*' "$OUT/fig2_method_ladder.svg" | head -1 | awk '{print $4}')
cat > "$S/wrap.html" <<HTML
<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;background:#fff}</style></head>
<body><img src="file://$OUT/fig2_method_ladder.svg" style="display:block;width:${W}px;height:${H}px"></body></html>
HTML
SCALE=$(python3 -c "print(2100/$W)")
google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
  --force-device-scale-factor=$SCALE --window-size=$W,$H \
  --screenshot="$OUT/fig2_method_ladder.png" "file://$S/wrap.html" 2>/dev/null
rm -rf "$S"
