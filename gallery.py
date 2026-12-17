"""Build the three wallpaper sizes for every bundled theme."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys

from render import BLOCKS, SIZES, THEMES, render


def build_theme(theme):
    folder = Path("wallpapers") / theme.name
    folder.mkdir(parents=True, exist_ok=True)
    for size in SIZES:
        render(folder / f"{size}.webp", theme, size, list(BLOCKS.items()))
    print(theme.name, flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else THEMES
    themes = sorted(p.parent for p in root.glob("*/colors.toml"))
    if not themes:
        sys.exit(f"No themes in {root}")
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(build_theme, themes))
