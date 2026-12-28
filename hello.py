"""Xác thực Windows Hello (PIN/vân tay/khuôn mặt) qua PowerShell, không cần cài thêm gói."""
import ctypes
import os
import subprocess
import threading

_busy = threading.Lock()

_SCRIPT = r"""
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Await($op, $type) {
    $task = $asTask.MakeGenericMethod($type).Invoke($null, @($op))
    $task.Wait() | Out-Null
    $task.Result
}
$null = [Windows.Security.Credentials.UI.UserConsentVerifier, Windows.Security.Credentials.UI, ContentType = WindowsRuntime]
$v = [Windows.Security.Credentials.UI.UserConsentVerifier]
$a = Await ($v::CheckAvailabilityAsync()) ([Windows.Security.Credentials.UI.UserConsentVerifierAvailability])
if ("$a" -ne 'Available') { Write-Output "$a"; exit }
$r = Await ($v::RequestVerificationAsync('Neko Tick: xac nhan de bat dau che do Jail')) ([Windows.Security.Credentials.UI.UserConsentVerificationResult])
Write-Output "$r"
"""

# Máy chưa cài Hello thì cho qua, không chặn chủ máy
_NO_HELLO = ('DeviceNotPresent', 'NotConfiguredForUser', 'DisabledByPolicy')


def verify():
    """True nếu được phép bắt đầu. Hủy, sai hoặc lỗi thì False."""
    if os.name != 'nt':
        return True
    if not _busy.acquire(blocking=False):
        return False  # đang có hộp xác thực rồi
    try:
        ctypes.windll.user32.AllowSetForegroundWindow(-1)  # cho hộp Hello nổi lên trên
        out = subprocess.run(
            ['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', _SCRIPT],
            capture_output=True, text=True, errors='replace', timeout=120,
            stdin=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW,
        ).stdout.strip()
        return out == 'Verified' or out in _NO_HELLO
    except (OSError, subprocess.SubprocessError):
        return False
    finally:
        _busy.release()
