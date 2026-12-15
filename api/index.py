import os, json, urllib.request
from http.server import BaseHTTPRequestHandler
TOKEN = "9196950636:AAHCHEWnqgook4lZuhdBPSdnney4XcC1PWI"
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type','application/json')
        self.end_headers()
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
                    reply = "اهلا فيك في بوت طارق - اليمن\n\nارسل لي اي رابط فيديو وانا احمله لك"
                else:
                    reply = "وصلتني رسالتك: " + text
                data = json.dumps({"chat_id": chat_id, "text": reply}).encode()
                req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=data, headers={'Content-Type':'application/json'})
                urllib.request.urlopen(req)
        except Exception as e:
            print(e)
        self.send_response(200)
        self.send_header('Content-type','application/json')
        self.end_headers()
        self.wfile.write(json.dumps({"ok":True}).encode())
