from base64 import b64encode
from html import escape
from pathlib import Path
import subprocess
import argparse
import tomllib

THEMES = Path("/usr/share/omarchy/themes")
SIZES = {"1280x800": (1280, 800), "2560x1440": (2560, 1440), "3840x2160": (3840, 2160)}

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


BLOCKS = dict(block for column in COLUMNS for block in column)


def custom_block(title, entries):
    rows = []
    for keys, action in entries:
        keys, action = keys.strip(), action.strip()
        if not keys and not action:
            continue
        if not keys or not action or len(keys) > 13 or len(action) > 22:
            raise ValueError("Fill in both keys (up to 13 characters) and action (up to 22).")
        rows.append((keys, action))
    if len(rows) > 8 or len(title.strip()) > 22:
        raise ValueError("Use up to 8 rows and a title of at most 22 characters.")
    return (title.strip() or "Custom", rows) if rows else None


def mix(a, b, weight):
    def rgb(color):
        return bytes.fromhex(color.removeprefix("#"))
    return "#" + bytes(round(x * (1 - weight) + y * weight)
                       for x, y in zip(rgb(a), rgb(b))).hex()


def svg_text(x, y, value, style, anchor="start"):
    return f'<text x="{x}" y="{y}" class="{style}" text-anchor="{anchor}">{escape(value)}</text>'


def card(x, y, title, rows):
    height = 37 + 20 * len(rows)
    yield f'<rect x="{x}" y="{y}" width="232" height="{height}" rx="8" class="card"/>'
    yield svg_text(x + 10, y + 20, title.upper(), "section")
    yield f'<path d="M{x + 9} {y + 28}h214" class="line"/>'
    for index, (keys, label) in enumerate(rows):
        row_y = y + 35 + index * 20
        yield f'<rect x="{x + 9}" y="{row_y}" width="90" height="15" rx="3" class="cap"/>'
        yield svg_text(x + 14, row_y + 11, keys, "key")
        yield svg_text(x + 106, row_y + 11, label, "action")


IMAGE_TYPES = {".webp", ".jpg", ".jpeg", ".png", ".avif", ".bmp", ".jxl"}


def stock_image(theme):
    folder = theme / "backgrounds"
    # Tokyo Night's first image repeats Starship's launch scene.
    if theme.name == "tokyo-night" and (folder / "1-winding-road.webp").is_file():
        return folder / "1-winding-road.webp"
    images = sorted(p for p in folder.glob("*")
                    if p.suffix.lower() in IMAGE_TYPES)
    if not images:
        raise ValueError(f"No stock background found for {theme.name}.")
    return images[0]


def build(theme, size, blocks, source=None):
    if not blocks:
        raise ValueError("Select at least one block or add custom shortcuts.")
    colors = tomllib.loads((theme / "colors.toml").read_text())
    bg, fg, accent = (colors[k] for k in ("background", "foreground", "accent"))
    ink = mix(fg, "#000000" if colors["mode"] == "light" else "#ffffff", .24)
    highlight = mix(accent, ink, .55)
    if source is None:
        source = stock_image(theme)
    if not source.is_file() or source.suffix.lower() not in IMAGE_TYPES:
        raise ValueError("Choose a still desktop image or turn off Current desktop image.")
    width, height = SIZES[size]
    background = subprocess.check_output([
        "magick", str(source) + "[0]", "-auto-orient", "-resize", size + "^",
        "-gravity", "center", "-extent", size, "-quality", "94", "jpeg:-",
    ])
    cols = (len(blocks) + 2) // 3
    rows = (len(blocks) + cols - 1) // cols
    scale = min(height / 800, width / max(1280, 244 * cols + 60))
    center = width / scale / 2
    top = height / scale / 2 - 400
    yield f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <title>Omarchy Keys</title>
    <style>
      .title {{ font: 800 21px "Noto Sans"; letter-spacing: 4px; fill: {ink}; }}
      .hint {{ font: bold 12px "JetBrainsMono Nerd Font"; fill: {ink}; }}
      .legend {{ font: 12px "JetBrainsMono Nerd Font"; fill: {ink}; letter-spacing: .5px; }}
      .section {{ font: bold 11px "Noto Sans"; fill: {highlight}; letter-spacing: 1px; }}
      .key {{ font: bold 10px "JetBrainsMono Nerd Font"; fill: {ink}; }}
      .action {{ font: 11px "Noto Sans"; fill: {ink}; }}
      .card {{ fill: {bg}; fill-opacity: .92; stroke: {highlight}; stroke-opacity: .35; }}
      .line {{ stroke: {highlight}; stroke-opacity: .28; }}
      .cap {{ fill: {mix(bg, accent, .17)}; stroke: {highlight}; stroke-opacity: .36; }}
    </style>'''
    encoded = b64encode(background).decode("ascii")
    yield f'<image width="{width}" height="{height}" xlink:href="data:image/jpeg;base64,{encoded}"/>'
    yield f'<rect width="100%" height="100%" fill="{bg}" opacity=".62"/>'
    yield f'<g transform="scale({scale}) translate({center} {top})">'
    yield svg_text(-134, 54, "SUP = SUPER    ⇧ = SHIFT", "legend", "end")
    yield svg_text(0, 49, "OMARCHY KEYS", "title", "middle")
    yield svg_text(0, 68, "Super-K All Keys", "hint", "middle")
    yield svg_text(134, 54, "^ = CTRL    ⌥ = ALT", "legend")
    for i, (title, entries) in enumerate(blocks):
        col, row = divmod(i, rows)
        x = 244 * (col - cols / 2) + 6
        y = 83 + (3 - rows) * 108 + row * 216
        yield from card(x, y, title, entries)
    yield '</g></svg>'


def render(output, theme, size, blocks, source=None):
    svg = "\n".join(build(theme, size, blocks, source)).encode()
    if output.suffix == ".svg":
        output.write_bytes(svg)
        return
    png = subprocess.check_output(["rsvg-convert"], input=svg)
    if output.suffix == ".webp":
        png = subprocess.check_output(["magick", "png:-", "-quality", "94", "webp:-"], input=png)
    output.write_bytes(png)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--theme", default="ethereal")
    parser.add_argument("--themes", type=Path, default=THEMES)
    parser.add_argument("--size", choices=SIZES, default="1280x800")
    args = parser.parse_args()
    render(args.output, args.themes / args.theme, args.size, list(BLOCKS.items()))
