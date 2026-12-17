# Omarchy Keys

Keep your shortcuts on the desktop. Choose a [ready-made wallpaper](#wallpapers) or [install the editor](#install-the-editor) to pick your own blocks.

![Ethereal wallpaper with 15 shortcut blocks](ethereal-keybindings-expanded.png)

**Super+K** opens Omarchy’s live shortcut list. The wallpapers use a fixed set of 109 rows from an Omarchy 4.0 alpha setup. Your bindings may differ.

## Install the editor

Run these commands in an Omarchy desktop terminal. The editor uses Python 3.11+, GTK 4, PyGObject, ImageMagick, librsvg, Noto Sans and JetBrainsMono Nerd Font.

```sh
git clone https://github.com/jimdawdy-hub/omarchy-cheatsheet-desktop.git
cd omarchy-cheatsheet-desktop
./install.sh
```

If dependencies are missing, install them and rerun the installer.

```sh
sudo pacman -S --needed python python-gobject gtk4 imagemagick librsvg noto-fonts ttf-jetbrains-mono-nerd
```

Press **Super+Shift+K** to edit the wallpaper. The installer appends one shortcut to `~/.config/hypr/bindings.lua` if the file exists and Hyprland reports the shortcut is free. You can always launch `~/.local/bin/omarchy-keys` directly.

![Omarchy Keys editor](editor.png)

1. Choose a theme for the colors and a resolution. Check **Current desktop image** to use your own still wallpaper, or leave it unchecked for the theme’s stock background. Tokyo Night uses Winding Road when available so it looks distinct from Starship. If an Omarchy Keys wallpaper is active, the editor reuses its original image to avoid duplicate text. Keep that image in place.
2. Select any of the 15 blocks. For a custom-only wallpaper, click **None**.
3. Click a **Keys** field. Click **Super**, **Shift ⇧**, and **Alt ⌥**, then type `~` to enter `SUP ⇧ ⌥ ~`. You can also click **Ctrl** or any arrow. Type the description in **Action**. These labels only change the wallpaper.
4. Scroll for up to eight rows. Clear both fields to remove a row. Each row fits up to 13 characters for keys and 22 for the action, subject to available width.
5. Click **Preview** to check the layout. **Save & Apply** remembers your choices and sets the wallpaper without switching the system theme.

To update an existing installation, close the editor, run `git pull --ff-only` in the repository, then rerun `./install.sh`. The editor reads custom rows saved by the previous version.

The editor saves settings in `~/.config/omarchy-keys/settings.json` and replaces its own `omarchy-keys.png` in the selected theme’s user backgrounds folder. To uninstall, remove the **Customize Omarchy Keys** line from `bindings.lua`, the launcher in `~/.local/bin` and the `~/.local/share/omarchy-keys` directory. You can keep the wallpapers and settings.

## Wallpapers

Open a file below and choose **Download raw file**. To use a file from the cloned repository, substitute your preferred theme and size in this example.

```sh
dest="$HOME/.config/omarchy/backgrounds/ethereal/keys-2560x1440.webp"
install -Dm644 wallpapers/ethereal/2560x1440.webp "$dest"
omarchy theme bg set "$dest"
```

| Theme | Original · 16∶10 | 2K / QHD · 16∶9 | 4K / UHD · 16∶9 |
| --- | --- | --- | --- |
| Anduril Bluechip | [1280×800](wallpapers/anduril-bluechip/1280x800.webp) | [2560×1440](wallpapers/anduril-bluechip/2560x1440.webp) | [3840×2160](wallpapers/anduril-bluechip/3840x2160.webp) |
| Catppuccin | [1280×800](wallpapers/catppuccin/1280x800.webp) | [2560×1440](wallpapers/catppuccin/2560x1440.webp) | [3840×2160](wallpapers/catppuccin/3840x2160.webp) |
| Catppuccin Latte | [1280×800](wallpapers/catppuccin-latte/1280x800.webp) | [2560×1440](wallpapers/catppuccin-latte/2560x1440.webp) | [3840×2160](wallpapers/catppuccin-latte/3840x2160.webp) |
| Ethereal | [1280×800](wallpapers/ethereal/1280x800.webp) | [2560×1440](wallpapers/ethereal/2560x1440.webp) | [3840×2160](wallpapers/ethereal/3840x2160.webp) |
| Everforest | [1280×800](wallpapers/everforest/1280x800.webp) | [2560×1440](wallpapers/everforest/2560x1440.webp) | [3840×2160](wallpapers/everforest/3840x2160.webp) |
| Flexoki Light | [1280×800](wallpapers/flexoki-light/1280x800.webp) | [2560×1440](wallpapers/flexoki-light/2560x1440.webp) | [3840×2160](wallpapers/flexoki-light/3840x2160.webp) |
| Gruvbox | [1280×800](wallpapers/gruvbox/1280x800.webp) | [2560×1440](wallpapers/gruvbox/2560x1440.webp) | [3840×2160](wallpapers/gruvbox/3840x2160.webp) |
| Hackerman | [1280×800](wallpapers/hackerman/1280x800.webp) | [2560×1440](wallpapers/hackerman/2560x1440.webp) | [3840×2160](wallpapers/hackerman/3840x2160.webp) |
| Jade Horse | [1280×800](wallpapers/jade-horse/1280x800.webp) | [2560×1440](wallpapers/jade-horse/2560x1440.webp) | [3840×2160](wallpapers/jade-horse/3840x2160.webp) |
| Kanagawa | [1280×800](wallpapers/kanagawa/1280x800.webp) | [2560×1440](wallpapers/kanagawa/2560x1440.webp) | [3840×2160](wallpapers/kanagawa/3840x2160.webp) |
| Last Horizon | [1280×800](wallpapers/last-horizon/1280x800.webp) | [2560×1440](wallpapers/last-horizon/2560x1440.webp) | [3840×2160](wallpapers/last-horizon/3840x2160.webp) |
| Lumon | [1280×800](wallpapers/lumon/1280x800.webp) | [2560×1440](wallpapers/lumon/2560x1440.webp) | [3840×2160](wallpapers/lumon/3840x2160.webp) |
| Lupine | [1280×800](wallpapers/lupine/1280x800.webp) | [2560×1440](wallpapers/lupine/2560x1440.webp) | [3840×2160](wallpapers/lupine/3840x2160.webp) |
| Matte Black | [1280×800](wallpapers/matte-black/1280x800.webp) | [2560×1440](wallpapers/matte-black/2560x1440.webp) | [3840×2160](wallpapers/matte-black/3840x2160.webp) |
| Miasma | [1280×800](wallpapers/miasma/1280x800.webp) | [2560×1440](wallpapers/miasma/2560x1440.webp) | [3840×2160](wallpapers/miasma/3840x2160.webp) |
| Nord | [1280×800](wallpapers/nord/1280x800.webp) | [2560×1440](wallpapers/nord/2560x1440.webp) | [3840×2160](wallpapers/nord/3840x2160.webp) |
| Retro 82 | [1280×800](wallpapers/retro-82/1280x800.webp) | [2560×1440](wallpapers/retro-82/2560x1440.webp) | [3840×2160](wallpapers/retro-82/3840x2160.webp) |
| Ristretto | [1280×800](wallpapers/ristretto/1280x800.webp) | [2560×1440](wallpapers/ristretto/2560x1440.webp) | [3840×2160](wallpapers/ristretto/3840x2160.webp) |
| Rose Pine | [1280×800](wallpapers/rose-pine/1280x800.webp) | [2560×1440](wallpapers/rose-pine/2560x1440.webp) | [3840×2160](wallpapers/rose-pine/3840x2160.webp) |
| Solitude | [1280×800](wallpapers/solitude/1280x800.webp) | [2560×1440](wallpapers/solitude/2560x1440.webp) | [3840×2160](wallpapers/solitude/3840x2160.webp) |
| Starship | [1280×800](wallpapers/starship/1280x800.webp) | [2560×1440](wallpapers/starship/2560x1440.webp) | [3840×2160](wallpapers/starship/3840x2160.webp) |
| Tokyo Night | [1280×800](wallpapers/tokyo-night/1280x800.webp) | [2560×1440](wallpapers/tokyo-night/2560x1440.webp) | [3840×2160](wallpapers/tokyo-night/3840x2160.webp) |
| Vantablack | [1280×800](wallpapers/vantablack/1280x800.webp) | [2560×1440](wallpapers/vantablack/2560x1440.webp) | [3840×2160](wallpapers/vantablack/3840x2160.webp) |
| White | [1280×800](wallpapers/white/1280x800.webp) | [2560×1440](wallpapers/white/2560x1440.webp) | [3840×2160](wallpapers/white/3840x2160.webp) |

## Rebuild

Run from the repository on Omarchy. The gallery builder reads each installed theme with a `colors.toml` and expects its stock artwork under `backgrounds/`.

```sh
python render.py ethereal-keybindings-expanded.png
python render.py nord.svg --theme nord --size 3840x2160
python gallery.py
python -m unittest -v test_app
./test_install.sh
```

The gallery uses [Omarchy palettes](https://github.com/basecamp/omarchy/tree/29239a5bd91041f408aa17ce07e92cb4f918c2bb/themes) and [Omarchy artwork](https://github.com/omacom/omarchy-themes-backgrounds/tree/9296ce85bd77913e15ec20176d72e6d57d698295) under the [upstream MIT notice](OMARCHY-LICENSE). The available themes depend on your Omarchy version.
