<div align="center">

# 🐱 Neko Tick

A Windows app that helps you focus on studying: timer, screen lock and music in one place.

![Version](https://img.shields.io/badge/version-1.3.0-6c8cff)
![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-0078d4)
![Python](https://img.shields.io/badge/python-3.10%2B-3776ab)

**[⬇️ Download latest](https://github.com/giahuyl6010/NekoTick/releases/latest)** · [Changelog](CHANGELOG.en.md) · [Report a bug](https://github.com/giahuyl6010/NekoTick/issues)

[Tiếng Việt](README.md) | **English**

</div>

## 🔒 Focus modes

| Mode | Behavior | Stop early |
|---|---|---|
| **Normal** | Countdown, use your PC as usual | Anytime |
| **Parent** | Full-screen overlay, window-switching keys blocked | Parent password |
| **Jail** | Locks every screen, up to 3 hours | Not possible |

> [!IMPORTANT]
> Parent/Jail sessions resume after a shutdown or restart. Jail asks for Windows Hello if it is set up. Save your work before starting.

## ✨ Features

- **Music player:** MP3, WAV, OGG, M4A, FLAC; albums, cover art, drag and drop
- **Dynamic Island:** inside the app or detached to the desktop
- **Statistics:** study time today, over the last 7 days and session history
- **Liquid Glass UI:** dark/light, animated wallpapers, 6 accent colors, Vietnamese/English

## 📦 Installation

1. Open the [Releases](https://github.com/giahuyl6010/NekoTick/releases) page.
2. Download the `Setup` file (`.exe`) under **Assets**.
3. Run it and follow the steps.

## 💻 Requirements

- Windows 10/11 (64-bit)
- Microsoft Edge WebView2 Runtime

## 🛠️ Run from source

Python 3.10 or later is required.

```bat
git clone https://github.com/giahuyl6010/NekoTick.git
cd NekoTick/NekoTickSource
pip install -r requirements.txt
python study_helper_liquid.py
```

Build (Inno Setup 6 is needed for the installer):

```bat
build_exe.bat
```

---

<div align="center">

Built with Python (pywebview), HTML, CSS and JavaScript.<br>
**HG Vibecode Finalboss**

</div>
