import http.client
import json
import threading
import unittest
from mcp_http import create_server
from mcp_stdio import VERSION
from protocols import mcp_definition
from validate import schema2020

TOKEN="local-ci-token-"+"x"*32
class HttpTests(unittest.TestCase):
    def setUp(self):
        self.server=create_server(TOKEN)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
    def tearDown(self):
        self.server.shutdown()
        self.thread.join(3)
        self.server.server_close()
    def send(self,doc=None,headers=None,path="/mcp",method="POST"):
        body=json.dumps(doc).encode()
        h={"Authorization":"Bearer "+TOKEN,"Content-Type":"application/json","MCP-Protocol-Version":VERSION,**(headers or {})}
        c=http.client.HTTPConnection("127.0.0.1",self.server.server_port,timeout=5)
        try:
            c.request(method,path,body,h)
            r=c.getresponse()
            data=r.read()
            return r.status,json.loads(data) if data else None
        finally: c.close()
    def request(self,method,**params):
        return {"jsonrpc":"2.0","id":1,"method":method,"params":{"_meta":{"io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/protocolVersion":VERSION},**params}}
    def test_http_discover_echo(self):
        status,body=self.send(self.request("server/discover"))
        self.assertEqual(status,200)
        self.assertTrue(mcp_definition("DiscoverResultResponse",body)["valid"])
        status,body=self.send(self.request("tools/call",name="echo",arguments={"value":"local"}))
        self.assertEqual(status,200)
        self.assertEqual(body["result"]["content"][0]["text"],"local")
    def test_http_auth_host_origin(self):
        for headers,status in [({"Authorization":"Bearer wrong"},401),({"Origin":"https://example.invalid"},403),({"Host":"example.invalid"},403)]:
            self.assertEqual(self.send(self.request("tools/list"),headers)[0],status)
    def test_http_version_media_and_methods(self):
        self.assertEqual(self.send(self.request("tools/list"),{"MCP-Protocol-Version":"wrong"})[0],400)
        self.assertEqual(self.send(self.request("tools/list"),{"Content-Type":"text/plain"})[0],415)
        self.assertEqual(self.send(None,method="GET")[0],405)
    def test_http_duplicate_security_headers(self):
        body=json.dumps(self.request("tools/list")).encode()
        defaults={"Host":f"127.0.0.1:{self.server.server_port}","Authorization":"Bearer "+TOKEN,"Content-Type":"application/json","MCP-Protocol-Version":VERSION}
        for header in defaults:
            c=http.client.HTTPConnection("127.0.0.1",self.server.server_port,timeout=5)
            try:
                c.putrequest("POST","/mcp",skip_host=True)
                for key,value in defaults.items(): c.putheader(key,value)
                c.putheader(header,defaults[header])
                c.putheader("Content-Length",str(len(body)))
                c.endheaders(body)
                response=c.getresponse()
                self.assertEqual(response.status,400,header)
                response.read()
            finally: c.close()
    def test_http_notification(self):
        status,body=self.send({"jsonrpc":"2.0","method":"notifications/cancelled","params":{"requestId":1}})
        self.assertEqual((status,body),(202,None))
    def test_http_oversize(self):
        self.assertEqual(self.send({"data":"x"*70000})[0],413)

class DialectTests(unittest.TestCase):
    def test_boolean_and_prefix_items(self):
        self.assertTrue(schema2020(True,{"x":1})["valid"])
        self.assertFalse(schema2020(False,1)["valid"])
        s={"type":"array","prefixItems":[{"type":"integer"}],"items":False}
        self.assertTrue(schema2020(s,[1])["valid"])
        self.assertFalse(schema2020(s,[1,2])["valid"])
    def test_contains_and_dependent_required(self):
        s={"contains":{"type":"integer"},"minContains":2,"maxContains":2}
        self.assertTrue(schema2020(s,[1,2,"x"])["valid"])
        self.assertFalse(schema2020(s,[1,"x"])["valid"])
        d={"dependentRequired":{"x":["y"]}}
        self.assertFalse(schema2020(d,{"x":1})["valid"])
    def test_dynamic_anchor_local(self):
        s={"$dynamicAnchor":"node","type":"object","properties":{"next":{"$dynamicRef":"#node"}}}
        self.assertTrue(schema2020(s,{"next":{}})["valid"])
        self.assertFalse(schema2020(s,{"next":3})["valid"])
