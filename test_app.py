"""Run in a graphical session. Uses disposable settings and mocks wallpaper activation."""
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

import app
from render import BLOCKS, SIZES, build, custom_block


class WallpaperTest(unittest.TestCase):
    def test_tokyo_night_avoids_starship_launch(self):
        with tempfile.TemporaryDirectory() as tmp:
            theme = Path(tmp) / "tokyo-night"
            folder = theme / "backgrounds"
            folder.mkdir(parents=True)
            launch = folder / "0-liftoff.webp"
            launch.touch()
            self.assertEqual(app.stock_image(theme), launch)
            road = folder / "1-winding-road.webp"
            road.touch()
            self.assertEqual(app.stock_image(theme), road)

    def test_header(self):
        svg = "\n".join(build(app.THEMES / "ethereal", "1280x800", list(BLOCKS.items())))
        self.assertEqual(svg.count("Super-K All Keys"), 1)
        self.assertNotIn("All keybindings", svg)
        self.assertLess(svg.index("OMARCHY KEYS"), svg.index("Super-K All Keys"))

    def test_custom(self):
        for invalid in ([("", "No keys")], [("K", "")], [("K", "Keys")] * 9):
            with self.assertRaises(ValueError):
                custom_block("", invalid)

    def test_editor(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            with patch.multiple(app, HOME=home, CONFIG=home / "settings.json",
                                CURRENT=home / "theme.name"):
                window = app.Editor(None)
                key, action = window.entries[0]
                for symbol in ("SUP", "⇧", "⌥"):
                    window.buttons[symbol].emit("clicked")
                key.insert_text("~", key.get_position())
                self.assertEqual(key.get_text(), "SUP ⇧ ⌥ ~")
                action.set_text("Console")
                window.update_wallpaper(None, False)
                self.assertIn("16 blocks", window.status.get_text())
                key.set_text("")
                action.set_text("")
                window.select(None, False)
                window.update_wallpaper(None, False)
                self.assertIn("Select at least one", window.status.get_text())
                window.checks["Launch"].set_active(True)
                window.title_entry.set_text("Tools & apps")
                for symbol in ("^", "↑"):
                    window.buttons[symbol].emit("clicked")
                self.assertEqual(key.get_text(), "^ ↑")
                action.set_text("Edit <keys>")
                original = app.stock_image(app.THEMES / "nord")
                link = home / "background"
                link.symlink_to(original)
                window.desktop.set_active(True)
                for i, (size, dimensions) in enumerate(SIZES.items()):
                    window.size.set_selected(i)
                    with patch.object(app, "subprocess") as process:
                        window.update_wallpaper(None, True)
                        self.assertIn("Applied", window.status.get_text())
                        file = home / ".config/omarchy/backgrounds/ethereal/omarchy-keys.png"
                        process.run.assert_called_once_with(
                            ["omarchy", "theme", "bg", "set", str(file)], check=True)
                        self.assertEqual(struct.unpack(">II", file.read_bytes()[16:24]), dimensions)
                link.unlink()
                link.symlink_to(file)
                restored = app.Editor(None)
                self.assertTrue(restored.desktop.get_active())
                self.assertEqual(app.desktop_image(restored.sources), original)
                self.assertEqual(restored.entries[0][0].get_text(), "^ ↑")
                self.assertEqual(restored.status.get_text(), "Preview · ethereal · 3840x2160 · 2 blocks")
                self.assertFalse(restored.checks["Menus"].get_active())
                self.assertEqual(restored.title_entry.get_text(), "Tools & apps")
                self.assertIsNotNone(restored.picture.get_paintable())


if __name__ == "__main__":
    unittest.main()
