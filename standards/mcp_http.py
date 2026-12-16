"""Loopback-only MCP JSON POST subset. No SSE, remote OAuth or sessions."""
import hashlib
import hmac
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from bounded_json import check_json, finite_float
from mcp_stdio import VERSION, MAX_LINE, dispatch, checked_error, unique_pairs, reject_constant

def create_server(token, port=0):
    if not isinstance(token,str) or len(token)<32 or not token.isascii():
        raise ValueError("A local bearer token of at least 32 ASCII characters is required")
    digest=hashlib.sha256(token.encode()).digest()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass
        def setup(self):
            super().setup()
            self.connection.settimeout(3)
        def reply(self,status,body=None):
            data=b"" if body is None else json.dumps(body,ensure_ascii=True,allow_nan=False).encode()
            self.send_response(status)
            self.send_header("Content-Type","application/json")
            self.send_header("Cache-Control","no-store")
            self.send_header("Connection","close")
            self.send_header("Content-Length",str(len(data)))
            if status==401: self.send_header("WWW-Authenticate","Bearer")
            self.end_headers()
            if data: self.wfile.write(data)
            self.close_connection=True
        def do_GET(self): self.reply(405)
        def do_DELETE(self): self.reply(405)
        def do_POST(self):
            if self.path!="/mcp": return self.reply(404)
            # Reject ambiguous security-sensitive singleton headers before interpretation.
            for name in ("Host","Authorization","Content-Type","MCP-Protocol-Version"):
                if len(self.headers.get_all(name) or [])>1: return self.reply(400)
            if self.headers.get("Host") not in (f"127.0.0.1:{self.server.server_port}","127.0.0.1"):
                return self.reply(403)
            if self.headers.get("Origin") is not None: return self.reply(403)
            auth=self.headers.get("Authorization","")
            if not auth.startswith("Bearer ") or not hmac.compare_digest(hashlib.sha256(auth[7:].encode()).digest(),digest):
                return self.reply(401)
            if self.headers.get("Transfer-Encoding") is not None: return self.reply(400)
            lengths=self.headers.get_all("Content-Length") or []
            if len(lengths)!=1 or not lengths[0].isascii() or not lengths[0].isdigit() or len(lengths[0])>8:
                return self.reply(411)
            size=int(lengths[0])
            if not 0<size<=MAX_LINE: return self.reply(413)
            if self.headers.get_content_type()!="application/json": return self.reply(415)
            if self.headers.get("MCP-Protocol-Version")!=VERSION: return self.reply(400)
            try:
                raw=self.rfile.read(size)
                if len(raw)!=size: return self.reply(400)
                doc=check_json(json.loads(raw.decode("utf-8"),object_pairs_hook=unique_pairs,parse_constant=reject_constant,parse_float=finite_float))
            except (ValueError,UnicodeError,RecursionError,TimeoutError):
                return self.reply(400)
            if isinstance(doc,dict) and "id" in doc:
                params=doc.get("params")
                meta=params.get("_meta") if isinstance(params,dict) else None
                if not isinstance(meta,dict) or meta.get("io.modelcontextprotocol/protocolVersion")!=VERSION:
                    return self.reply(400)
            try:
                result=dispatch(doc)
            except (ValueError,RecursionError):
                return self.reply(400)
            return self.reply(202 if result is None else 200,result)
    return HTTPServer(("127.0.0.1",port),Handler)
