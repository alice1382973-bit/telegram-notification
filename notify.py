from datetime import datetime
from zoneinfo import ZoneInfo
import urllib.parse
import urllib.request

TOKEN = "8985673964:AAESQvUiNgf_GmVN0OwrV-a-83fMx-JVjK8"
CHAT_ID = "9228138679"

taipei_now = datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y-%m-%d %H:%M:%S")

message = (
    "🎉 主動通知測試成功！\n"
    "這是我的 Telegram 作業。\n"
    f"發送時間：{taipei_now}"
)

url = (
    f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    f"?chat_id={CHAT_ID}&text={urllib.parse.quote(message)}"
)

with urllib.request.urlopen(url) as response:
    print("Status:", response.status)
