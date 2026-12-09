from base64 import b64encode
from html import escape
from pathlib import Path
import subprocess
import sys

STOCK = Path("/usr/share/omarchy/themes/ethereal/backgrounds/1-cosmic.webp")
COLUMNS = [
    [
        ("Launch", [
            ("SUP Enter", "Terminal"),
            ("SUP ⇧ Enter", "Browser"),
            ("SUP ⇧ F", "File manager"),
            ("SUP ⇧ ⌥ F", "File manager here"),
            ("SUP ⇧ ⌥ B", "Private browser"),
            ("SUP ⇧ N", "Editor"),
            ("SUP ⇧ Q", "Calculator"),
            ("SUP ⌥ Space", "App launcher"),
        ]),
        ("Menus", [
            ("SUP Space", "Omarchy menu"),
            ("SUP K", "All keybindings"),
            ("SUP Esc", "System menu"),
            ("SUP ^ T", "Themes"),
            ("SUP ^ Space", "Wallpapers"),
            ("SUP ^ H", "Hardware menu"),
            ("SUP ^ O", "Toggles menu"),
            ("SUP ^ L", "Lock screen"),
        ]),
        ("Capture", [
            ("Print", "Screenshot"),
            ("⌥ Print", "Screen recording"),
            ("SUP Print", "Color picker"),
            ("SUP ^ Print", "Extract text (OCR)"),
            ("SUP ^ C", "Capture menu"),
            ("SUP ^ S", "Share a file"),
            ("SUP ^ .", "Transcode media"),
        ]),
    ],
    [
        ("Workspaces", [
            ("SUP 1–0", "Switch to workspace"),
            ("SUP ⇧ 1–0", "Send window there"),
            ("SUP ⇧ ⌥ 1–0", "Send and stay here"),
            ("SUP Tab", "Next workspace"),
            ("SUP ⇧ Tab", "Previous workspace"),
            ("SUP ^ Tab", "Former workspace"),
            ("SUP Wheel↓", "Next with scroll"),
            ("SUP Wheel↑", "Previous with scroll"),
        ]),
        ("Width & size", [
            ("SUP −", "Expand left"),
            ("SUP =", "Shrink left"),
            ("SUP ⇧ −", "Shrink up"),
            ("SUP ⇧ =", "Expand down"),
            ("+ ⌥", "Smaller resize step"),
            ("+ ^", "Larger resize step"),
            ("SUP ⌥ Home", "Save window width"),
            ("SUP Home", "Restore saved width"),
        ]),
        ("Monitors", [
            ("^ ⌥ Tab", "Focus next monitor"),
            ("⇧ ^ ⌥ Tab", "Focus prior monitor"),
            ("SUP ⇧ ^ ←↑↓→", "Send window"),
            ("SUP ⇧ ⌥ ←↑↓→", "Send workspace"),
            ("SUP /", "Increase scale"),
            ("SUP ⌥ /", "Decrease scale"),
            ("SUP ^ D", "Display controls"),
        ]),
    ],
    [
        ("Tiling & layout", [
            ("SUP T", "Float / tile window"),
            ("SUP J", "Toggle split direction"),
            ("SUP P", "Pseudo-tile window"),
            ("SUP L", "Cycle layout"),
            ("SUP ⌥ L", "Cycle layout back"),
            ("SUP ⇧ Bksp", "Toggle gaps"),
            ("SUP ^ Bksp", "Single-window square"),
            ("SUP Bksp", "Toggle transparency"),
        ]),
        ("Window state", [
            ("SUP W / Q", "Close window"),
            ("^ ⌥ Del", "Close all windows"),
            ("SUP F", "Fullscreen"),
            ("SUP ^ F", "Tiled fullscreen"),
            ("SUP ⌥ F", "Full width"),
            ("SUP O", "Float and pin"),
            ("SUP M", "Minimize to dock"),
            ("SUP ^ ⌥ F", "Fullscreen desktop"),
        ]),
        ("Scratchpad & console", [
            ("SUP S", "Toggle scratchpad"),
            ("SUP ⌥ S", "Send to scratchpad"),
            ("SUP ~", "Toggle Quake console"),
            ("SUP ⇧ ~", "Send to Quake console"),
            ("SUP ⌥ Enter", "Tmux"),
            ("SUP ^ Enter", "Herdr"),
            ("^ Space", "Terminal prefix input"),
        ]),
    ],
    [
        ("Window groups", [
            ("SUP G", "Toggle grouping"),
            ("SUP ⌥ G", "Remove from group"),
            ("SUP ⌥ ←↑↓→", "Send to nearby group"),
            ("SUP ^ ←", "Focus group left"),
            ("SUP ^ →", "Focus group right"),
            ("SUP ⌥ Tab", "Next group window"),
            ("SUP ⇧ ⌥ Tab", "Prior group window"),
            ("SUP ⌥ 1–5", "Jump to group window"),
        ]),
        ("Focus & cycling", [
            ("SUP ←↑↓→", "Focus neighboring tile"),
            ("⌥ Tab", "Focus next and raise"),
            ("⇧ ⌥ Tab", "Focus prior and raise"),
            ("SUP ⌥ Wheel↓", "Next in group"),
            ("SUP ⌥ Wheel↑", "Previous in group"),
        ]),
        ("Clipboard & input", [
            ("SUP A", "Select all"),
            ("SUP C / V / X", "Copy / paste / cut"),
            ("SUP ^ V", "Clipboard history"),
            ("SUP ^ E", "Emoji picker"),
            ("SUP I", "Next input language"),
            ("SUP ⇧ I", "Prior input language"),
            ("SUP ^ I", "Toggle lock on idle"),
        ]),
    ],
    [
        ("Move & resize windows", [
            ("SUP ⇧ ←↑↓→", "Swap neighboring tile"),
            ("SUP LMB", "Drag to move"),
            ("SUP RMB", "Drag to resize"),
            ("SUP ⇧ 1–0", "Send to workspace"),
            ("SUP ⇧ ⌥ 1–0", "Send without following"),
            ("SUP ⇧ ^ ←↑↓→", "Send to monitor"),
            ("SUP ⌥ ←↑↓→", "Send to nearby group"),
        ]),
        ("System controls", [
            ("SUP ⇧ Space", "Toggle top bar"),
            ("SUP ^ A", "Audio"),
            ("SUP ^ B", "Bluetooth"),
            ("SUP ^ N", "Network"),
            ("SUP ^ P", "Power"),
            ("SUP ^ Z", "Zoom in"),
            ("SUP ^ ⌥ Z", "Reset zoom"),
        ]),
        ("Time & reminders", [
            ("SUP ^ R", "Set reminder"),
            ("SUP ^ ⌥ R", "Show reminders"),
            ("SUP ⇧ ^ R", "Clear reminders"),
            ("SUP ^ ⌥ T", "Show time"),
            ("SUP ^ ⌥ D", "Calendar"),
            ("SUP ^ ⌥ E", "World clock"),
            ("SUP ^ ⌥ W", "Toggle weather"),
        ]),
    ],
]

def svg_text(x, y, value, style, anchor="start"):
    return f'<text x="{x}" y="{y}" class="{style}" text-anchor="{anchor}">{escape(value)}</text>'

def card(x, y, title, rows):
    card_height = 37 + 20 * len(rows)
    color = "#192440" if title in {"Window groups", "Move & resize windows"} else "#111831"
    yield f'<rect x="{x}" y="{y}" width="232" height="{card_height}" rx="8" fill="{color}" fill-opacity=".90" stroke="#6477ad" stroke-opacity=".38"/>'
    yield svg_text(x + 10, y + 20, title.upper(), "section")
    yield f'<path d="M{x + 9} {y + 28}h214" stroke="#8494c9" stroke-opacity=".23"/>'
    for index, (keys, label) in enumerate(rows):
        row_y = y + 35 + index * 20
        yield f'<rect x="{x + 9}" y="{row_y}" width="90" height="15" rx="3" fill="#222f51" stroke="#5b6f9c" stroke-opacity=".53"/>'
        yield svg_text(x + 14, row_y + 11, keys, "key")
        yield svg_text(x + 106, row_y + 11, label, "action")

def build():
    background = subprocess.check_output([
        "magick", str(STOCK), "-resize", "1280x800^",
        "-gravity", "center", "-extent", "1280x800", "-quality", "88", "jpeg:-",
    ])
    yield '''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="800" viewBox="0 0 1280 800">
    <title>Omarchy Keys</title>
    <style>
      .title { font: 800 21px "Noto Sans"; letter-spacing: 4px; fill: #ffd0aa; }
      .legend { font: 12px "JetBrainsMono Nerd Font"; fill: #b8c7e5; letter-spacing: .5px; }
      .section { font: 750 11px "Noto Sans"; fill: #c6cffd; letter-spacing: 1.15px; }
      .key { font: 650 10px "JetBrainsMono Nerd Font"; fill: #e1e7ff; }
      .action { font: 11px "Noto Sans"; fill: #e3d9db; }
    </style>
    <defs>
      <linearGradient id="shade" x2="0" y2="1">
        <stop stop-color="#060a18" stop-opacity=".73"/>
        <stop offset=".65" stop-color="#060a18" stop-opacity=".57"/>
        <stop offset="1" stop-color="#060a18" stop-opacity=".78"/>
      </linearGradient>
    </defs>'''
    encoded = b64encode(background).decode("ascii")
    yield f'<image width="1280" height="800" xlink:href="data:image/jpeg;base64,{encoded}"/>'
    yield '<rect width="1280" height="800" fill="url(#shade)"/>'
    yield svg_text(506, 59, "SUP = SUPER    ⇧ = SHIFT", "legend", "end")
    yield svg_text(640, 61, "OMARCHY KEYS", "title", "middle")
    yield svg_text(774, 59, "^ = CTRL    ⌥ = ALT", "legend")
    for column_index, column in enumerate(COLUMNS):
        x = 36 + column_index * 244
        for y, (title, rows) in zip((80, 292, 515), column):
            yield from card(x, y, title, rows)
    yield '</svg>'

if __name__ == "__main__":
    Path(sys.argv[1]).write_text("\n".join(build()) + "\n", encoding="utf-8")
