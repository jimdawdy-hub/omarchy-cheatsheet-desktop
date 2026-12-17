#!/usr/bin/env bash
set -eu
export HOME="$(mktemp -d)"
trap 'rm -rf "$HOME"' EXIT
export PATH="$HOME/bin:$PATH"
mkdir -p "$HOME/bin" "$HOME/.config/hypr"
bindings="$HOME/.config/hypr/bindings.lua"
echo "-- Personal bindings" > "$bindings"
cat > "$HOME/bin/hyprctl" <<'EOF'
#!/usr/bin/env bash
echo "$BINDS"
EOF
chmod +x "$HOME/bin/hyprctl"
export BINDS='[{"modmask":65,"key":"K","keycode":0}]'
./install.sh
test "$(cat "$bindings")" = "-- Personal bindings"
export BINDS='[{"modmask":64,"key":"K","keycode":0}]'
./install.sh
./install.sh
test "$(grep -c 'Customize Omarchy Keys' "$bindings")" = 1
grep -Fxq -- "-- Personal bindings" "$bindings"
test -x "$HOME/.local/bin/omarchy-keys"
