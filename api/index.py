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
                elif "tiktok" in text:
                    send_msg(chat_id, "⏳ جاري التحميل... انتظر شوية 🔥")
                    try:
                        api = "https://api.tikwm.com/api/?url=" + urllib.parse.quote(text)
                        req = urllib.request.Request(api, headers={'User-Agent':'Mozilla/5.0'})
                        with urllib.request.urlopen(req, timeout=30) as r:
                            j = json.loads(r.read())
                        data = j.get("data", {})
                        video_url = data.get("play") or data.get("wmplay") or data.get("hdplay")
                        if video_url:
                            req2 = urllib.request.Request(video_url, headers={'User-Agent':'Mozilla/5.0', 'Referer':'https://www.tiktok.com/'})
                            with urllib.request.urlopen(req2, timeout=50) as r2:
                                open("/tmp/video.mp4","wb").write(r2.read())
                            send_file(chat_id, "/tmp/video.mp4", "تم التحميل ✅ بدون علامة مائية\nبوت طارق - اليمن")
                            try: os.remove("/tmp/video.mp4")
                            except: pass
                        else:
                            send_msg(chat_id, "❌ الرابط مو صحيح، ارسل رابط فيديو تيك توك حقيقي من تطبيق تيك توك نفسه")
                    except Exception as e:
                        send_msg(chat_id, "❌ حصل خطأ، جرب رابط ثاني من تيك توك")
                elif text.startswith("http"):
                    send_msg(chat_id, "حاليا البوت يدعم تيك توك فقط ✅\nارسل رابط تيك توك 👇")
                else:
                    send_msg(chat_id, "ارسل لي رابط تيك توك 👇")
        except Exception as e:
            print(e)
        self.send_response(200); self.send_header('Content-type','application/json'); self.end_headers()
        self.wfile.write(json.dumps({"ok":True}).encode())
