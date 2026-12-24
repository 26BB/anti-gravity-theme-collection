# Anti Gravity Theme Collection

Custom UI theme plugins for Antigravity with animated Home and Chat SVG wallpapers.

## Included Themes

| Plugin | Presets | Mode |
| --- | --- | --- |
| `coral-critters` | Coral Contrast, Coral Dusk, Coral Critters | Dark & Light |
| `gemini-3-orbit` | Gemini Orbit | Dark & Light |

## Previews

### Coral Critters
![Coral Critters preview](previews/coral-critters.png)

### Gemini Orbit
![Gemini Orbit preview](previews/gemini-3-orbit.jpg)

## Install

1. Clone or download this repository.
2. Copy the theme folder(s) you want into `~/.gemini/config/plugins/`:
   - **Windows (PowerShell):**
     ```powershell
     Copy-Item -Recurse .\coral-critters, .\gemini-3-orbit "$env:USERPROFILE\.gemini\config\plugins\"
     ```
   - **macOS / Linux:**
     ```bash
     cp -r coral-critters gemini-3-orbit ~/.gemini/config/plugins/
     ```
3. Open the plugin in Antigravity and click **Apply** under **Themes** (or switch anytime under **Settings > Appearance > Preset**).
