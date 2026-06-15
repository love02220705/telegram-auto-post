import os
import time
import requests

BOT_TOKEN = os.environ["BOT_TOKEN"]
WELCOME_TEXT = os.environ.get("WELCOME_TEXT", "🎉 歡迎新朋友加入百威VIP群！")
API = f"https://api.telegram.org/bot{BOT_TOKEN}"

offset = None

while True:
    try:
        res = requests.get(f"{API}/getUpdates", params={
            "timeout": 30,
            "offset": offset
        }).json()

        for update in res.get("result", []):
            offset = update["update_id"] + 1

            message = update.get("message", {})
            chat_id = message.get("chat", {}).get("id")
            new_members = message.get("new_chat_members", [])

            for member in new_members:
                name = member.get("first_name", "新朋友")
                username = member.get("username")

                if username:
                    mention = f"@{username}"
                else:
                    mention = name

                text = f"""🎉 歡迎 {mention} 加入【百威VIP群】🎉

歡迎新朋友加入🥳

📢 群內會不定期公布：
🎁 抽獎活動
🔥 VIP福利
📌 最新公告
📌 請大家一起維持良好的聊天環境，一起多分享交流，出遊更愉快順利~
記得先查看置頂公告!🍀"""

                requests.post(f"{API}/sendMessage", data={
                    "chat_id": chat_id,
                    "text": text
                })

    except Exception as e:
        print("Error:", e)

    time.sleep(2)
