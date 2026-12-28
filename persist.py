"""Lưu phiên Parent/Jail ra file để tắt máy mở lại vẫn khóa tiếp."""
import json
import os
import sys
from pathlib import Path

LOCKED = ('parent', 'jail')
JAIL_MAX = 3 * 3600


def desktop():
    """Thư mục Desktop thật (kể cả khi bị chuyển sang OneDrive)."""
    if os.name == 'nt':
        import ctypes
        buf = ctypes.create_unicode_buffer(260)
        if ctypes.windll.shell32.SHGetFolderPathW(None, 0x10, None, 0, buf) == 0:
            return Path(buf.value)
    return Path.home() / 'Desktop'


def path_for(data_path):
    # Đang test thì để ở Desktop cho dễ thấy; bản thật vẫn ở LOCALAPPDATA
    if os.environ.get('NEKOTICK_DEV') == '1' and not getattr(sys, 'frozen', False):
        return desktop() / 'active_session.json'
    return Path(data_path).with_name('active_session.json')


def save(path, record):
    tmp = Path(str(path) + '.tmp')
    try:
        tmp.write_text(json.dumps(record), encoding='utf-8')
        os.replace(tmp, path)  # ghi nguyên tử, mất điện không làm hỏng file
    except OSError as exc:
        print(f'Không lưu được phiên: {exc}')


def load(path):
    """Trả về phiên hợp lệ hoặc None. File hỏng/vô lý thì bỏ, không khóa."""
    try:
        r = json.loads(Path(path).read_text(encoding='utf-8'))
        mode, duration, remaining = r['mode'], int(r['duration']), int(r['remaining'])
        limit = JAIL_MAX if mode == 'jail' else 86400
        if mode in LOCKED and 1 <= remaining <= duration <= limit:
            return {'mode': mode, 'duration': duration, 'remaining': remaining,
                    'started': str(r.get('started') or '') or None}
    except (OSError, ValueError, KeyError, TypeError, OverflowError):
        pass
    clear(path)
    return None


def clear(path):
    try:
        Path(path).unlink()
    except OSError:
        pass


def set_autostart(on):
    """Chỉ bản .exe mới tự khởi động cùng Windows."""
    if os.name != 'nt' or not getattr(sys, 'frozen', False):
        return
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r'Software\Microsoft\Windows\CurrentVersion\Run',
                            0, winreg.KEY_SET_VALUE) as key:
            if on:
                winreg.SetValueEx(key, 'NekoTick', 0, winreg.REG_SZ, f'"{sys.executable}"')
            else:
                winreg.DeleteValue(key, 'NekoTick')
    except OSError:
        pass
