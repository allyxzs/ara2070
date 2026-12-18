import json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from .core import AGENT,PORT,assess,demo
from .web import PAGE
class H(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def send_body(self,code,ctype,body):
        b=body.encode(); self.send_response(code); self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": self.send_body(200,"text/html; charset=utf-8",PAGE)
        elif self.path=="/api/health": self.send_body(200,"application/json",json.dumps({"ok":True,"agente":AGENT,"porta":PORT}))
        elif self.path=="/api/demo": self.send_body(200,"application/json",json.dumps(demo()))
        else: self.send_body(404,"application/json",json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/assess": self.send_body(404,"application/json",json.dumps({"error":"not found"})); return
        try:
            j=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            self.send_body(200,"application/json",json.dumps(assess(j.get("values",j))))
        except Exception: self.send_body(400,"application/json",json.dumps({"error":"invalid json"}))
def make_server(port=PORT): return ThreadingHTTPServer(("127.0.0.1",port),H)
def serve():
    print(f"{AGENT} http://127.0.0.1:{PORT}"); make_server().serve_forever()
