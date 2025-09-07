# ---------------- تثبيت الحزم ----------------
!pip install telethon nest_asyncio --quiet
!apt install aria2 -y

import nest_asyncio
import time
import os
from telethon import TelegramClient

# ---------------- تطبيق nest_asyncio ----------------
nest_asyncio.apply()

# ---------------- بياناتك ----------------
api_id = 22180955
api_hash = "70986252b9e93d6545454cd2d0dcc33b"
phone_number = "+213782957296"   # رقمك مع رمز الدولة
channel_id = -1002744912133     # معرف القناة
video_url = "https://dayt-fer-o20.gamescdn.online:183/d/2kna2bdcmi3hdr7ecukkdnqsuvqpsea44zeslw3d7xgqy7y6qei422x6a43ez4en7mzb7pc6/video.mp4"  # مثلا mp4 link
local_file = "/content/video.mp4"

# ---------------- تحميل الملف بسرعة ----------------
print("⬇️ بدء تنزيل الفيديو...")
!aria2c -x 16 -s 16 -k 1M -o "{os.path.basename(local_file)}" -d "/content" "{video_url}"
print("✅ تم تنزيل الفيديو بنجاح!")

# ---------------- رفع الملف للتليجرام ----------------
client = TelegramClient("session", api_id, api_hash)

async def upload_file():
    await client.start(phone_number)
    print("🔑 تم تسجيل الدخول بنجاح!")

    print("⬆️ بدء رفع الفيديو...")
    start_time = time.time()
    await client.send_file(channel_id, local_file, caption="📽️ فيديو جديد")
    upload_time = time.time() - start_time

    file_size_MB = os.path.getsize(local_file) / (1024 * 1024)
    upload_speed = file_size_MB / upload_time

    print("✅ تم رفع الفيديو بنجاح!")
    print(f"⏱️ مدة الرفع: {upload_time:.2f} ثانية")
    print(f"⚡ متوسط سرعة الرفع: {upload_speed:.2f} MB/s")

# ---------------- تشغيل ----------------
await upload_file()
