import os, json, urllib.request, urllib.parse, uuid
from http.server import BaseHTTPRequestHandler
TOKEN = "9196950636:AAHCHEWnqgook4lZuhdBPSdnney4XcC1PWI"

def send_msg(chat_id, text):
    data = json.dumps({"chat_id": chat_id, "text": text}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=data, headers={'Content-Type':'application/json'})
    urllib.request.urlopen(req, timeout=20)

def send_file(chat_id, path, caption):
    boundary = uuid.uuid4().hex
    with open(path, 'rb') as f:
        file_data = f.read()
    body = b''
    body += f'--{boundary}\r\nContent-Disposition: form-data; name="chat_id"\r\n\r\n{chat_id}\r\n'.encode()
    body += f'--{boundary}\r\nContent-Disposition: form-data; name="caption"\r\n\r\n{caption}\r\n'.encode()
    body += f'--{boundary}\r\nContent-Disposition: form-data; name="video"; filename="video.mp4"\r\nContent-Type: video/mp4\r\n\r\n'.encode() + file_data + f'\r\n--{boundary}--\r\n'.encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendVideo", data=body, headers={'Content-Type': f'multipart/form-data; boundary={boundary}'})
    urllib.request.urlopen(req, timeout=60)

def get_cobalt_url(text):
    # يشتغل لكل البرامج: انستا - يوتيوب - فيسبوك - تويتر - تيك توك
    try:
        data = json.dumps({"url": text}).encode()
        req = urllib.request.Request("https://api.cobalt.tools/api/json", data=data, headers={'Content-Type':'application/json', 'Accept':'application/json'})
        with urllib.request.urlopen(req, timeout=25) as r:
            j = json.loads(r.read())
        if j.get("url"):
            return j["url"]
        # اذا رجع قائمة
        if j.get("picker"):
            return j["picker"][0].get("url")
    except:
        pass
    return None

def get_tikwm_url(text):
    apis = [
        "https://www.tikwm.com/api/?url=" + urllib.parse.quote(text),
        "https://api.tikwm.com/api/?url=" + urllib.parse.quote(text),
    ]
    for api in apis:
        try:
            req = urllib.request.Request(api, headers={'User-Agent':'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=20) as r:
                j = json.loads(r.read())
            d = j.get("data", {})
            u = d.get("play") or d.get("wmplay") or d.get("hdplay")
            if u:
                return u
        except:
            continue
    return None

def get_video(text):
    if "tiktok" in text:
        u = get_tikwm_url(text)
        if u: return u
    # جرب كوبالت لكل البرامج
    u = get_cobalt_url(text)
    if u: return u
    # اخر محاولة تيك توك
    if "tiktok" in text:
        return get_tikwm_url(text)
    return None

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header('Content-type','application/json'); self.end_headers()
        self.wfile.write(json.dumps({"ok":True}).encode())
    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length)
        try:
            update = json.loads(body)
            msg = update.get("message", {})
            chat_id = msg.get("chat", {}).get("id")
            text = msg.get("text", "")
            if chat_id and text:
                if text == "/start":
                    send_msg(chat_id, "👋 اهلا فيك في بوت طارق - اليمن 🇾🇪\n\n🔥 بوت تحميل من كل البرامج بدون علامة مائية\n\n✅ تيك توك\n✅ انستقر
