# Changelog — Neko Tick

## [1.3.0] — 2026-12-28
### New
- Parent/Jail sessions are saved: after a shutdown or restart the lock resumes with the same time left.
- The `.exe` build starts with Windows while a locked session is unfinished.
- Windows Hello check before starting Jail (skipped if Hello is not set up).
- Test mode when running from Python (`NEKOTICK_DEV=1`).

### Changed
- Jail is limited to 3 hours.
- `build_exe.bat` also builds the installer.

### Fixed
- App froze when re-locking a restored session.
- Window did not go fullscreen after a reboot.
- The app could be quit from the tray before the lock resumed.

## [1.2.1] — 2026-12-27
### Improved
- Less frequent Island sync and state polling; Settings and History redraw only on changes.
- Animations pause while the app is in the tray; Stardust runs at ~30 fps.
- Music metadata is cached, UPX compression is off, and `mutagen` is in `requirements.txt`.
- The Island can only be dragged by its top strip; empty areas of the in-app Island pass clicks through.
- The collapsed desktop Island only catches clicks around the small pill.

### Fixed
- Quitting left the desktop Island open and the tray icon frozen.
- The desktop Island showed up on the taskbar in the installed build.
