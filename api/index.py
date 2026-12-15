import os, json, urllib.request, urllib.parse
from http.server import BaseHTTPRequestHandler
TOKEN = "9196950636:AAHCHEWnqgook4lZuhdBPSdnney4XcC1PWI"
def send_msg(chat_id, text):
    data = json.dumps({"chat_id": chat_id, "text": text}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=data, headers={'Content-Type':'application/json'})
    urllib.request.urlopen(req)
def send_video_url(chat_id, video_url, caption):
    data = json.dumps({"chat_id": chat_id, "video": video_url, "caption": caption}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendVideo", data=data, headers={'Content-Type':'application/json'})
    urllib.request.urlopen(req)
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
                    send_msg(chat_id, "👋 اهلا فيك في بوت طارق - اليمن 🇾🇪\n\n🔥 بوت تحميل تيك توك بدون علامة مائية\n\n👇 ارسل رابط تيك توك الآن")
                elif "tiktok" in text or "vt.tiktok" in text:
                    send_msg(chat_id, "⏳ جاري التحميل... انتظر شوية 🔥")
                    try:
                        api = "https://www.tikwm.com/api/?url=" + urllib.parse.quote(text)
                        req = urllib.request.Request(api, headers={'User-Agent':'Mozilla/5.0'})
                        with urllib.request.urlopen(req, timeout=30) as r:
                            j = json.loads(r.read())
                        data = j.get("data", {})
                        video_url = data.get("play") or data.get("wmplay")
                        if video_url:
                            send_video_url(chat_id, video_url, "تم التحميل ✅ بدون علامة مائية\nبوت طارق - اليمن")
                        else:
                            send_msg(chat_id, "❌ ما قدرت احمل، جرب رابط تيك توك ثاني")
                    except Exception as e:
                        send_msg(chat_id, "❌ حصل خطأ، جرب رابط ثاني")
                elif text.startswith("http"):
                    send_msg(chat_id, "حاليا البوت يدعم تيك توك فقط ✅\nارسل رابط تيك توك 👇\nقريبا بنضيف انستقرام ويوتيوب")
                else:
                    send_msg(chat_id, "ارسل لي رابط تيك توك 👇")
        except Exception as e:
            print(e)
        self.send_response(200); self.send_header('Content-type','application/json'); self.end_headers()
        self.wfile.write(json.dumps({"ok":True}).encode())
