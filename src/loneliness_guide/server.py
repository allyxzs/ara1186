
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo
from .web import PAGINA
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def _send(self,code,ct,body):
        b=body.encode(); self.send_response(code); self.send_header("Content-Type",ct)
        self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": self._send(200,"text/html; charset=utf-8",PAGINA)
        elif self.path=="/api/health": self._send(200,"application/json",'{"ok":true,"agente":"ara1186","porta":11860}')
        elif self.path=="/api/demo": self._send(200,"application/json",json.dumps(demo()))
        else: self._send(404,"application/json",'{"error":"not found"}')
    def do_POST(self):
        if self.path!="/api/analyze": self._send(404,"application/json",'{"error":"not found"}'); return
        n=int(self.headers.get("Content-Length",0)); body=self.rfile.read(min(n,1<<20))
        try: self._send(200,"application/json",json.dumps(analyze(json.loads(body))))
        except Exception as e: self._send(400,"application/json",json.dumps({"error":str(e)}))
def serve():
    print("ARA 1186 Loneliness Guide at http://127.0.0.1:11860")
    HTTPServer(("127.0.0.1",11860),Handler).serve_forever()
