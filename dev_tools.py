"""Công cụ test, CHỈ chạy khi chạy bằng Python với NEKOTICK_DEV=1."""
import ctypes
import faulthandler
import os
import subprocess
import sys
import threading
import time

import persist

BUTTONS_JS = """
(() => {
  if (document.getElementById('devBox')) return;
  const box = document.createElement('div');
  box.id = 'devBox';
  box.style.cssText = 'position:fixed;left:12px;bottom:12px;z-index:99999;display:flex;gap:8px';
  [['Giả lập restart', 'restart'], ['Giả lập shutdown (30s)', 'shutdown']].forEach(([text, act]) => {
    const b = document.createElement('button');
    b.textContent = text;
    b.style.cssText = 'padding:6px 10px;border-radius:8px;border:1px solid #f66;background:#300;color:#fff';
    b.onclick = () => fetch('/api/dev/' + act, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: '{}'});
    box.appendChild(b);
  });
  document.body.appendChild(box);
})();
"""


def enabled():
    return os.environ.get('NEKOTICK_DEV') == '1' and not getattr(sys, 'frozen', False)


def simulate(state, delay):
    """Tắt ngang như mất điện rồi mở lại sau `delay` giây."""
    with state.lock:
        state.sync_session_locked(force=True)
    code = 'import sys,time,subprocess; time.sleep(float(sys.argv[1])); subprocess.Popen(sys.argv[2:])'
    subprocess.Popen([sys.executable, '-c', code, str(delay), sys.executable, os.path.abspath(sys.argv[0])])
    threading.Timer(0.3, os._exit, args=(0,)).start()


def auto_release(state, seconds):
    """Lưới an toàn khi test: sau khi khôi phục, tự xóa phiên và thoát."""
    restored_at = state.started_iso

    def release():
        # Chỉ cứu khi đúng phiên khôi phục đó vẫn còn đang khóa
        if state.engine.active and state.started_iso == restored_at:
            persist.clear(state.session_file)
            os._exit(0)

    t = threading.Timer(seconds, release)
    t.daemon = True
    t.start()


def watch_exit_hotkey(state):
    """Ctrl+Shift+F12: xóa phiên đã lưu và thoát hẳn."""
    if os.name != 'nt':
        return

    # Ghi vị trí của mọi luồng sau 20 giây, để biết app treo ở đâu
    global _log
    _log = open(state.session_file.with_name('nekotick_hang.log'), 'w', encoding='utf-8')
    faulthandler.dump_traceback_later(20, file=_log)

    def loop():
        down = ctypes.windll.user32.GetAsyncKeyState
        while not all(down(k) & 0x8000 for k in (0x11, 0x10, 0x7B)):
            time.sleep(0.05)
        with state.lock:
            persist.clear(state.session_file)
        os._exit(0)

    threading.Thread(target=loop, daemon=True).start()
