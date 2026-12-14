import os, json, urllib.request

TOKEN = os.environ.get("BOT_TOKEN")

def send(chat_id, text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = json.dumps({"chat_id": chat_id, "text": text}).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req)

def handler(request):
    try:
        body = json.loads(request.body)
        msg = body.get("message", {})
        chat_id = msg.get("chat", {}).get("id")
        text = msg.get("text", "")
        if text == "/start":
            send(chat_id, "أهلا بك في بوت طارق ✅")
        elif chat_id:
            send(chat_id, f"وصلتني رسالتك: {text}")
        return {"statusCode": 200, "body": "ok"}
    except Exception as e:
        return {"statusCode": 200, "body": str(e)}
