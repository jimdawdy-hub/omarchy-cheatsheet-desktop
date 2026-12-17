import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Pango

from render import BLOCKS, SIZES, THEMES, custom_block, render

HOME = Path.home()
CONFIG = HOME / ".config/omarchy-keys/settings.json"
CURRENT = HOME / ".local/state/omarchy/current/theme.name"


def dropdown(options, selected):
    widget = Gtk.DropDown.new_from_strings(options)
    if selected in options:
        widget.set_selected(options.index(selected))
    return widget


class Editor(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app, title="Omarchy Keys", default_width=980, default_height=660)
        settings = json.loads(CONFIG.read_text()) if CONFIG.exists() else {}
        themes = sorted(p.parent.name for p in THEMES.glob("*/colors.toml"))
        current = CURRENT.read_text().strip() if CURRENT.exists() else "ethereal"

        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14,
                       margin_top=18, margin_bottom=18, margin_start=20, margin_end=20)
        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.set_child(root)
        scroll = Gtk.ScrolledWindow(vexpand=True)
        scroll.set_child(body)
        root.append(scroll)
        bar = Gtk.Box(spacing=12)
        body.append(bar)
        bar.append(Gtk.Label(label="Omarchy Keys", css_classes=["title-1"], hexpand=True, xalign=0))
        self.theme = dropdown(themes, settings.get("theme", current))
        self.size = dropdown(list(SIZES), settings.get("size"))
        bar.append(self.theme)
        bar.append(self.size)

        content = Gtk.Box(spacing=18, vexpand=True)
        body.append(content)
        left = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=False)
        content.append(left)
        actions = Gtk.Box(spacing=6)
        left.append(actions)
        actions.append(Gtk.Label(label="Blocks", css_classes=["heading"], hexpand=True, xalign=0))
        for label, active in (("All", True), ("None", False)):
            button = Gtk.Button(label=label, css_classes=["flat"])
            button.connect("clicked", self.select, active)
            actions.append(button)
        self.checks = {}
        for name in BLOCKS:
            check = Gtk.CheckButton(label=name, active=name in settings.get("blocks", BLOCKS))
            self.checks[name] = check
            left.append(check)

        right = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8, hexpand=True)
        content.append(right)
        self.picture = Gtk.Picture(can_shrink=True, vexpand=True, height_request=190)
        right.append(self.picture)
        right.append(Gtk.Label(label="Custom block", xalign=0, css_classes=["heading"]))
        self.title_entry = Gtk.Entry(placeholder_text="Block title (optional)", text=settings.get("title", ""))
        right.append(self.title_entry)
        right.append(Gtk.Label(label="Up to 8 lines, e.g. SUP ⇧ K | Edit wallpaper   ·   Display only",
                               xalign=0, css_classes=["dim-label"]))
        self.editor = Gtk.TextView(monospace=True, top_margin=6, left_margin=8)
        self.editor.get_buffer().set_text(settings.get("text", ""))
        area = Gtk.ScrolledWindow(min_content_height=88, has_frame=True)
        area.set_child(self.editor)
        right.append(area)
        footer = Gtk.Box(spacing=10, margin_start=20, margin_end=20, margin_bottom=14)
        root.append(footer)
        self.status = Gtk.Label(xalign=0, hexpand=True, wrap=True, max_width_chars=50)
        footer.append(self.status)
        for label, apply in (("Preview", False), ("Save & Apply", True)):
            button = Gtk.Button(label=label)
            if apply:
                button.add_css_class("suggested-action")
            button.connect("clicked", self.update_wallpaper, apply)
            footer.append(button)
        self.update_wallpaper(None, False)

    def select(self, button, active):
        for check in self.checks.values():
            check.set_active(active)

    def update_wallpaper(self, button, apply):
        try:
            if not self.theme.get_selected_item():
                raise ValueError(f"No themes found in {THEMES}.")
            theme = self.theme.get_selected_item().get_string()
            size = self.size.get_selected_item().get_string()
            names = [name for name, check in self.checks.items() if check.get_active()]
            blocks = [(name, BLOCKS[name]) for name in names]
            title = self.title_entry.get_text()
            buffer = self.editor.get_buffer()
            text = buffer.get_text(*buffer.get_bounds(), False)
            extra = custom_block(title, text)
            if extra:
                self.check_width(extra[0].upper(), "Noto Sans Bold 11px", 212 - len(extra[0]))
                for keys, action in extra[1]:
                    self.check_width(keys, "JetBrainsMono Nerd Font Bold 10px", 81)
                    self.check_width(action, "Noto Sans 11px", 118)
                blocks.append(extra)
            with TemporaryDirectory() as tmp:
                image = Path(tmp) / "preview.png"
                render(image, THEMES / theme, size, blocks)
                self.picture.set_filename(str(image))
                if apply:
                    dest = HOME / ".config/omarchy/backgrounds" / theme / "omarchy-keys.png"
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    pending = dest.with_suffix(".tmp")
                    pending.write_bytes(image.read_bytes())
                    pending.replace(dest)
                    subprocess.run(["omarchy", "theme", "bg", "set", str(dest)], check=True)
                    CONFIG.parent.mkdir(parents=True, exist_ok=True)
                    CONFIG.write_text(json.dumps(dict(theme=theme, size=size, blocks=names,
                                                       title=title, text=text), indent=2))
            self.status.set_text(f"{'Applied' if apply else 'Preview'} · {theme} · {size} · {len(blocks)} blocks")
        except (ValueError, OSError, subprocess.CalledProcessError) as exc:
            self.status.set_text(str(exc))

    def check_width(self, text, font, maximum):
        layout = self.create_pango_layout(text)
        layout.set_font_description(Pango.FontDescription.from_string(font))
        if layout.get_pixel_size()[0] > maximum:
            raise ValueError(f"Shorten “{text}” to fit the card.")


def activate(app):
    window = app.get_active_window() or Editor(app)
    window.present()


if __name__ == "__main__":
    app = Gtk.Application(application_id="io.github.jimdawdy_hub.OmarchyKeys")
    app.connect("activate", activate)
    raise SystemExit(app.run())
