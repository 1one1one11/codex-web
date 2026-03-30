import csv, os, json
from urllib.request import urlopen, Request

def load():
    rows = []
    with open("config/blogs.csv", encoding="utf-8") as f:
        next(f)
        for line in f:
            blog_id, name, cat = [x.strip() for x in line.split(",")]
            rows.append((blog_id, name, cat))
    return rows

def send(msg):
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    data = json.dumps({
        "chat_id": chat_id,
        "text": msg
    }).encode("utf-8")
    req = Request(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data=data,
        headers={"Content-Type":"application/json"},
        method="POST"
    )
    with urlopen(req, timeout=20) as r:
        print(r.read().decode("utf-8"))

if __name__ == "__main__":
    blogs = load()
    text = "📮 네이버 블로그 브리핑 봇 실행됨\\n" + "\\n".join([f"- {c} | {n} ({b})" for b,n,c in blogs])
    send(text)
