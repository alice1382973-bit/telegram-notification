import requests

# =========================
# 1. Telegram 設定（依作業需求寫入程式碼）
# =========================
TELEGRAM_BOT_TOKEN = "8985673964:AAESQvUiNgf_GmVN0OwrV-a-83fMx-JVjK8"
TELEGRAM_CHAT_ID = "你的_TELEGRAM_CHAT_ID"

# =========================
# 2. 地點與降雨門檻設定
# =========================
LATITUDE = 25.0143
LONGITUDE = 121.4672
LOCATION_NAME = "新北市板橋區"
RAIN_THRESHOLD = 60


def send_telegram_message(text: str) -> None:
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
    }
    resp = requests.post(url, json=payload, timeout=15)
    resp.raise_for_status()


def check_rain_probability() -> str:
    """透過 Open-Meteo API 取得每日最高降雨機率，超過 60% 提醒帶傘"""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "daily": "precipitation_probability_max",
        "timezone": "Asia/Taipei",
        "forecast_days": 1,
    }
    resp = requests.get(url, params=params, timeout=15)
    resp.raise_for_status()
    data = resp.json()

    probs = data.get("daily", {}).get("precipitation_probability_max", [])
    max_prob = probs[0] if probs else None

    if max_prob is not None and max_prob > RAIN_THRESHOLD:
        return f"☔【降雨提醒】{LOCATION_NAME}今日最高降雨機率 {max_prob}%（超過 {RAIN_THRESHOLD}%），出門記得帶傘！"
    if max_prob is not None:
        return f"🌤【降雨資訊】{LOCATION_NAME}今日最高降雨機率 {max_prob}%（未超過 {RAIN_THRESHOLD}%）。"
    return f"🌤【降雨資訊】{LOCATION_NAME}目前查無降雨機率資料。"


def get_suspension_info() -> str:
    """取得台灣停班停課訊息"""
    candidate_urls = [
        "https://cdn.jsdelivr.net/gh/thishdg/dgpa-stop-work-class@main/data.json",
    ]

    for url in candidate_urls:
        try:
            resp = requests.get(url, timeout=15)
            if resp.status_code == 200:
                items = resp.json()
                if isinstance(items, list) and len(items) > 0:
                    lines = ["📢【台灣停班停課訊息】"]
                    for row in items[:25]:
                        if isinstance(row, dict):
                            county = row.get("county") or row.get("地區") or ""
                            status = row.get("status") or row.get("情形") or row.get("description") or ""
                            if county or status:
                                lines.append(f"• {county}：{status}")
                    if len(lines) > 1:
                        return "\n".join(lines)
                return "📢【台灣停班停課訊息】目前無停班停課公告（正常上班上課）。"
        except Exception:
            continue

    return "📢【台灣停班停課訊息】目前無法取得即時停班停課清單，請以人事行政總處公告為準。"


def main() -> None:
    rain_msg = check_rain_probability()
    suspension_msg = get_suspension_info()

    final_message = f"{rain_msg}\n\n{suspension_msg}"
    print(final_message)
    send_telegram_message(final_message)


if __name__ == "__main__":
    main()
