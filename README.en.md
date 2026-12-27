# Neko Tick (v1.2.0)

> A Windows desktop app that helps you focus on studying, with a **Liquid Glass** interface (Edge WebView2), a built-in music player + a **Dynamic Island** synced inside and outside the window, and 3 session lock modes (**Normal**, **Parent**, **Jail**).  
> **Publisher:** HG Vibecode Finalboss

---

## Key Features

1. **Focus sessions (`Study Session` tab)**
   - Circular countdown timer, direct input and adjustment of **Hours / Minutes / Seconds**, quick presets (`15′`, `25′`, `45′`, `60′`, `90′`).
   - **3 session protection modes:**
     - **Normal:** Pause, resume or end early at any time.
     - **Parent:** Full-screen overlay, window-switching shortcuts locked, PBKDF2-protected password required to stop early.
     - **Jail:** Deep focus with a 2-step warning (including a 3-second countdown and warning sound on step 2), covers all monitors, blocks `Alt+Tab` / `Alt+F4` / `Win` / `Ctrl+Esc`, and takes back focus until time is up.
   - Independent Python timer (`monotonic`), so the app unlocks on time even if the UI lags.

2. **Built-in music player & Dynamic Island (`Music` tab)**
   - Scans your local music folder (`.mp3`, `.wav`, `.ogg`, `.m4a`, `.flac`), groups albums by subfolder, reads metadata and cover art (`mutagen`).
   - **Drag and drop** one or more music files onto the `Music` tab to save them to the music folder and switch to the last dropped track (stopped).
   - **Dynamic gradient background** that follows the cover art of the album you are viewing.
   - **`Open folder`** button (opens the music folder in Windows Explorer) and **`↻ Refresh`** (loads new songs/albums while keeping your current album and playing track).
   - **Dynamic Island with 2 modes (Single Source of Truth):**
     - **In-app Island:** Floating Liquid Glass bar with compact/expanded states, spinning disc, EQ waves, seeking, volume, favorites and shuffle.
     - **Desktop Overlay:** Press the detach button (`↗`) to move the same Dynamic Island onto the desktop (WebView2 GPU transparency + `DwmExtendFrameIntoClientArea`). Drag it anywhere, hidden from the Taskbar/Alt+Tab, click-through on transparent areas, always on top in every mode, and press (`↙`) to dock it back into the app.

3. **History & statistics (`History` tab)**
   - Study time today and over the last 7 days (with a bar chart), total sessions and a detailed timeline.
   - Stored locally at `%LOCALAPPDATA%\study_helper.json`.

4. **Personalization (`Settings` tab)**
   - **Dark / light theme**, **motion effects** on/off, **Vietnamese / English**.
   - **5 animated wallpapers:** `Aurora`, `Waves`, `Stardust`, `Pulse`, `Static`.
   - **6 accent colors:** `Ocean`, `Sakura`, `Emerald`, `Sunset`, `Violet`, `Gold`.
   - **Sound:** completion chime, master volume, **music folder** selection.
   - **Session lock:** set or change the Parent password.

5. **System tray**
   - Press `×` on the main window to minimize to the system tray (music and sessions keep running).
   - Right-click the tray icon → **Open Neko Tick** or **Exit**.

---

## Requirements

- **Operating system:** Windows 10 / 11 (with Microsoft Edge WebView2 Runtime).
- **Python:** 3.10 or later (to run from source).
