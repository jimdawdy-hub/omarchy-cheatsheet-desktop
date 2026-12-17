#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
for program in python magick rsvg-convert omarchy; do
  command -v "$program" >/dev/null || { echo "Missing $program. See README.md." >&2; exit 1; }
done
python -c 'import app'
dir="$HOME/.local/share/omarchy-keys"
bin="$HOME/.local/bin/omarchy-keys"
install -d "$dir" "$(dirname "$bin")"
install -m644 render.py app.py "$dir/"
cat > "$bin" <<'EOF'
#!/usr/bin/env bash
exec python "$HOME/.local/share/omarchy-keys/app.py"
EOF
chmod +x "$bin"
echo "Installed $bin"

bindings="$HOME/.config/hypr/bindings.lua"
bind='o.bind("SUPER + SHIFT + K", "Customize Omarchy Keys", "$HOME/.local/bin/omarchy-keys")'
if [[ ! -f "$bindings" ]]; then
  echo "No bindings.lua. Run $bin directly."
elif grep -Fxq "$bind" "$bindings"; then
  echo "Super+Shift+K already configured."
elif ! active=$(hyprctl -j binds) || ! python -c '
import json, sys
binds = json.load(sys.stdin)
sys.exit(not isinstance(binds, list) or any(
    b["modmask"] == 65 and (b["key"].lower() == "k" or b["keycode"] == 45)
    for b in binds))
' <<<"$active"; then
  echo "Super+Shift+K is taken or could not be checked. Run $bin directly."
else
  printf '\n%s\n' "$bind" >> "$bindings"
  echo "Added Super+Shift+K to $bindings."
fi
