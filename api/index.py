import os, json, urllib.request, urllib.parse, uuid
from http.server import BaseHTTPRequestHandler
TOKEN = "9196950636:AAHCHEWnqgook4lZuhdBPSdnney4XcC1PWI"

def send_msg(chat_id, text):
    try:
        data = json.dumps({"chat_id": chat_id, "text": text}).encode()
        req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=data, headers={'Content-Type':'application/json'})
        urllib.request.urlopen(req, timeout=15)
    except: pass

def send_file(chat_id, path, caption):
    boundary = uuid.uuid4().hex
    with open(path, 'rb') as f:
        file_data = f.read()
    body = b''
    body += f'--{boundary}\r\nContent-Disposition: form-data; name="chat_id"\r\n\r\n{chat_id}\r\n'.encode()
    body += f'--{boundary}\r\nContent-Disposition: form-data; name="caption"\r\n\r\n{caption}\r\n'.encode()
    body += f'--{boundary}\r\nContent-Disposition: form-data; name="video"; filename="video.mp4"\r\nContent-Type: video/mp4\r\n\r\n'.encode() + file_data + f'\r\n--{boundary}--\r\n'.encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendVideo", data=body, headers={'Content-Type': f'multipart/form-data; boundary={boundary}'})
    urllib.request.urlopen(req, timeout=50)

def download_file(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0', 'Referer':'https://www.google.com/'})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read()

def get_tiktok(text):
    for api in ["https://www.tikwm.com/api/?url=" + urllib.parse.quote(text), "https://api.tikwm.com/api/?url=" + urllib.parse.quote(text)]:
        try:
            req = urllib.request.Request(api, headers={'User-Agent':'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=15) as r:
                j = json.loads(r.read())
            u = j.get("data", {}).get("play") or j.get("data", {}).get("wmplay")
            if u: return u
        except: continue
    return None

def get_other(text):
    # انستقرام - يوتيوب - فيسبوك - تويتر
    # نجرب سيرفر vreden
    try:
        if "instagram" in text:
            api = "https://api.vreden.my.id/api/igdownload?url=" + urllib.parse.quote(text)
        elif "youtube" in text or "youtu.be" in text:
            api = "https://api.vreden.my.id/api/ytmp4?url=" + urllib.parse.quote(text)
        elif "facebook" in text or "fb.watch" in text:
            api = "https://api.vreden.my.id/api/fbdownload?url=" + urllib.parse.quote(text)
        elif "x.com" in text or "twitter" in text:
            api = "https://api.vreden.my.id/api/twitter?url=" + urllib.parse.quote(text)
        else:
            return None
        req = urllib.request.Request(api, headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as r:
            j = json.loads(r.read())
        res = j.get("result") or j.get("data") or {}
        if isinstance(res, list):
            res = res[0] if res else {}
        u = res.get("url") or res.get("download") or res.get("hd") or res.get("sd") or res.get("video")
        return u
    except:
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
                    send_msg(chat_id, "👋 اهلا فيك في بوت طارق - اليمن 🇾🇪\n\n🔥 بوت تحميل من كل البرامج\n\n✅ تيك توك بدون علامة مائية\n✅ انستقرام\n✅ يوتيوب\n✅ فيسبوك\n✅ تويتر\n\n👇 ارسل أي رابط الآن")
                elif "tiktok" in text:
                    send_msg(chat_id, "⏳ جاري تحميل تيك توك... 🔥")
                    try:
                        u = get_tiktok(text)
                        if u:
                            open("/tmp/video.mp4","wb").write(download_file(u))
                            send_file(chat_id, "/tmp/video.mp4", "تم التحميل ✅ بدون علامة مائية\nبوت طارق - اليمن 🇾🇪")
                        else:
                            send_msg(chat_id, "❌ السيرفر مشغول، جرب بعد دقيقة")
                    except:
                        send_msg(chat_id, "❌ حصل خطأ، جرب بعد شوية")
                elif text.startswith("http"):
                    send_msg(chat_id, "⏳ جاري التحميل... انتظر شوية 🔥")
                    try:
                        u = get_other(text)
                        if u:
                            open("/tmp/video.mp4","wb").write(download_file(u))
                            send_file(chat_id, "/tmp/video.mp4", "تم التحميل ✅\nبوت طارق - اليمن 🇾🇪")
                        else:
                            send_msg(chat_id, "❌ ما قدرت احمل من هذا الرابط\nجرب رابط ثاني، او تأكد انه عام\n\nتيك توك يشتغل 100% ✅")
                    except:
                        send_msg(chat_id, "❌ حصل خطأ، جرب رابط تيك توك ✅")
                else:
                    send_msg(chat_id, "ارسل لي رابط من أي برنامج 👇")
        except: pass
        self.send_response(200); self.send_header('Content-type','application/json'); self.end_headers()
        self.wfile.write(json.dumps({"ok":True}).encode())
