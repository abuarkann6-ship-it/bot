import os, json, urllib.request, subprocess, glob, sys
from http.server import BaseHTTPRequestHandler
TOKEN = "9196950636:AAHCHEWnqgook4lZuhdBPSdnney4XcC1PWI"
def send_msg(chat_id, text):
    data = json.dumps({"chat_id": chat_id, "text": text}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=data, headers={'Content-Type':'application/json'})
    urllib.request.urlopen(req)
def send_video(chat_id, path, caption):
    import uuid
    boundary = uuid.uuid4().hex
    with open(path, 'rb') as f:
        file_data = f.read()
    body = b''
    body += f'--{boundary}\r\nContent-Disposition: form-data; name="chat_id"\r\n\r\n{chat_id}\r\n'.encode()
    body += f'--{boundary}\r\nContent-Disposition: form-data; name="caption"\r\n\r\n{caption}\r\n'.encode()
    body += f'--{boundary}\r\nContent-Disposition: form-data; name="video"; filename="video.mp4"\r\nContent-Type: video/mp4\r\n\r\n'.encode() + file_data + f'\r\n--{boundary}--\r\n'.encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendVideo", data=body, headers={'Content-Type': f'multipart/form-data; boundary={boundary}'})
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
                    send_msg(chat_id, "👋 اهلا فيك في بوت طارق - اليمن 🇾🇪\n\n🔥 بوت تحميل من كل البرامج\n✅ تيك توك - انستقرام - فيسبوك - يوتيوب\n\n👇 ارسل الرابط الآن")
                elif text.startswith("http"):
                    send_msg(chat_id, "⏳ جاري التحميل... انتظر شوية 🔥")
                    try:
                        for f in glob.glob("/tmp/video.*"):
                            try: os.remove(f)
                            except: pass
                        out = "/tmp/video.%(ext)s"
                        cmd = [sys.executable, "-m", "yt_dlp", "-f", "mp4[height<=480]/best[height<=480]/best", "-o", out, text]
                        subprocess.run(cmd, timeout=55, capture_output=True)
                        files = glob.glob("/tmp/video.*")
                        if files:
                            send_video(chat_id, files[0], "تم التحميل ✅ بوت طارق")
                            for f in files:
                                try: os.remove(f)
                                except: pass
                        else:
                            send_msg(chat_id, "❌ ما قدرت احمل، جرب رابط تيك توك صغير")
                    except Exception as e:
                        send_msg(chat_id, "❌ حصل خطأ، جرب رابط ثاني")
                else:
                    send_msg(chat_id, "ارسل لي رابط فيديو 👇")
        except Exception as e:
            print(e)
        self.send_response(200); self.send_header('Content-type','application/json'); self.end_headers()
        self.wfile.write(json.dumps({"ok":True}).encode())
