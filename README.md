<div align="center">

# 🐱 Neko Tick

Ứng dụng Windows giúp bạn tập trung học tập: hẹn giờ, khóa máy và nghe nhạc trong một nơi.

![Version](https://img.shields.io/badge/version-1.3.0-6c8cff)
![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-0078d4)
![Python](https://img.shields.io/badge/python-3.10%2B-3776ab)

**[⬇️ Tải bản mới nhất](https://github.com/giahuyl6010/NekoTick/releases/latest)** · [Lịch sử thay đổi](CHANGELOG.md) · [Báo lỗi](https://github.com/giahuyl6010/NekoTick/issues)

**Tiếng Việt** | [English](README.en.md)

</div>

## 🔒 Chế độ tập trung

| Chế độ | Hành vi | Dừng sớm |
|---|---|---|
| **Thường** | Đếm ngược, dùng máy bình thường | Tự do |
| **Parent** | Phủ toàn màn hình, khóa phím chuyển cửa sổ | Cần mật khẩu Parent |
| **Jail** | Khóa tất cả màn hình, tối đa 3 tiếng | Không thể |

> [!IMPORTANT]
> Phiên Parent/Jail vẫn tiếp tục sau khi tắt hoặc khởi động lại máy. Jail yêu cầu xác thực Windows Hello nếu máy đã cài. Hãy lưu công việc trước khi bắt đầu.

## ✨ Tính năng

- **Trình phát nhạc:** MP3, WAV, OGG, M4A, FLAC; album, ảnh bìa, kéo thả
- **Dynamic Island:** dùng trong app hoặc tách ra desktop
- **Thống kê:** thời gian học hôm nay, 7 ngày qua và lịch sử phiên
- **Giao diện Liquid Glass:** sáng/tối, hình nền động, 6 màu, Việt/Anh

## 📦 Cài đặt

1. Mở trang [Releases](https://github.com/giahuyl6010/NekoTick/releases).
2. Tải file `Setup` (`.exe`) trong mục **Assets**.
3. Chạy file và làm theo hướng dẫn.

## 💻 Yêu cầu

- Windows 10/11 (64-bit)
- Microsoft Edge WebView2 Runtime

## 🛠️ Chạy từ mã nguồn

Cần Python 3.10 trở lên.

```bat
git clone https://github.com/giahuyl6010/NekoTick.git
cd NekoTick/NekoTickSource
pip install -r requirements.txt
python study_helper_liquid.py
```

Đóng gói (cần Inno Setup 6 để tạo file cài đặt):

```bat
build_exe.bat
```

---

<div align="center">

Viết bằng Python (pywebview), HTML, CSS và JavaScript.<br>
**HG Vibecode Finalboss**

</div>
