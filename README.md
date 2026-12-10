# Omarchy desktop cheatsheet

A 1280 × 800 Ethereal wallpaper with 110 shortcut rows. It covers window tiling, groups, workspaces, and common desktop actions, with space at the bottom for the dock.

![Omarchy keybindings wallpaper](ethereal-keybindings-expanded.png)

## Install

From this repository, copy the PNG to Omarchy's user background folder and select it.

```sh
install -Dm644 ethereal-keybindings-expanded.png \
  "$HOME/.config/omarchy/backgrounds/ethereal/ethereal-keybindings-expanded.png"
omarchy theme bg set "$HOME/.config/omarchy/backgrounds/ethereal/ethereal-keybindings-expanded.png"
```

Press **Super+K** to see your current shortcuts. The wallpaper reflects an Omarchy 4.0 alpha setup.

## Customize
The easiest way to customize is tell your AI Agent what you want changed: use a different them, pick different keybindings, etc.

Edit the shortcut rows in `render.py`. To rebuild, install Python 3, ImageMagick, librsvg, Noto Sans, and JetBrainsMono Nerd Font. The script uses the Cosmic background from your Omarchy installation.

```sh
python3 render.py cheatsheet.svg
rsvg-convert cheatsheet.svg -o ethereal-keybindings-expanded.png
```

The [Cosmic artwork from Omarchy](https://github.com/omacom/omarchy-themes-backgrounds/blob/9296ce85bd77913e15ec20176d72e6d57d698295/ethereal/1-cosmic.webp) is distributed with the [upstream MIT notice](OMARCHY-LICENSE).
