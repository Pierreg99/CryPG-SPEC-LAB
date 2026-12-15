import json
from pathlib import Path
import subprocess
import sys
import unittest
from mcp_stdio import VERSION, MAX_LINE, dispatch
from protocols import mcp_definition
from asyncapi_semantics import check_semantics, pointer_tokens, dereference

ROOT = Path(__file__).resolve().parents[1]

def req(method, params=None, rid=1, version=VERSION):
    return {"jsonrpc":"2.0","id":rid,"method":method,
            "params":{"_meta":{"io.modelcontextprotocol/clientCapabilities":{},
                               "io.modelcontextprotocol/protocolVersion":version},
                      **(params or {})}}

def exchange(*messages):
    data = b"".join(m if isinstance(m, bytes) else (json.dumps(m)+"\n").encode()
                    for m in messages)
    result = subprocess.run([sys.executable,str(ROOT/"standards/mcp_stdio.py")],
                            input=data,capture_output=True,timeout=10)
    return result, [json.loads(line) for line in result.stdout.splitlines()]

class RuntimeTests(unittest.TestCase):
    def test_stdio_discover_list_echo(self):
        process, replies = exchange(req("server/discover",rid=1),
            req("tools/list",rid=2),req("tools/call",{"name":"echo","arguments":{"value":"Cryo ✓"}},rid=3))
        self.assertEqual(process.returncode,0,process.stderr)
        self.assertEqual([x["id"] for x in replies],[1,2,3])
        for definition, response in zip(("DiscoverResultResponse","ListToolsResultResponse","CallToolResultResponse"),replies):
            self.assertTrue(mcp_definition(definition,response)["valid"],response)
        self.assertEqual(replies[2]["result"]["content"][0]["text"],"Cryo ✓")
    def test_version_rejection(self):
        response = dispatch(req("tools/list",version="2025-11-25"))
        self.assertEqual(response["error"]["code"],-32022)
        self.assertTrue(mcp_definition("UnsupportedProtocolVersionError",response)["valid"])
    def test_unknown_method_tool_and_bad_arguments(self):
        self.assertEqual(dispatch(req("not/a/method"))["error"]["code"],-32601)
        self.assertEqual(dispatch(req("tools/call",{"name":"shell"}))["error"]["code"],-32602)
        self.assertTrue(dispatch(req("tools/call",{"name":"echo","arguments":{"value":3}}))["result"]["isError"])
    def test_malformed_duplicate_and_batch(self):
        process, replies = exchange(b'{"jsonrpc":"2.0","jsonrpc":"2.0"}\n',b'{broken\n',[])
        self.assertEqual(process.returncode,0)
        self.assertEqual([r["error"]["code"] for r in replies],[-32700,-32700,-32600])
    def test_bounded_frame(self):
        process,replies = exchange(b"x"*(MAX_LINE+1)+b"\n")
        self.assertEqual(process.returncode,2)
        self.assertEqual(replies[0]["error"]["code"],-32600)
    def test_notifications_no_response(self):
        process,replies=exchange({"jsonrpc":"2.0","method":"notifications/cancelled","params":{"requestId":1}},req("tools/list"))
        self.assertEqual(process.returncode,0)
        self.assertEqual(len(replies),1)
    def test_valid_asyncapi_link(self):
        doc={"asyncapi":"3.0.0","info":{"title":"test","version":"1.0.0"},
             "channels":{"events":{"address":"events","messages":{"notice":{"name":"Notice","payload":{"type":"object"}}}}},
             "operations":{"sendNotice":{"action":"send","channel":{"$ref":"#/channels/events"},
                            "messages":[{"$ref":"#/channels/events/messages/notice"}]}}}
        self.assertTrue(check_semantics(doc)["valid"],check_semantics(doc))
        doc["operations"]["sendNotice"]["messages"][0]["$ref"]="#/channels/events/messages/missing"
        self.assertFalse(check_semantics(doc)["valid"])
    def test_asyncapi_wrong_channel(self):
        doc={"asyncapi":"3.1.0","info":{"title":"test","version":"1.0.0"},
             "channels":{},"operations":{"sendNotice":{"action":"send","channel":{"$ref":"#/channels/missing"}}}}
        self.assertFalse(check_semantics(doc)["valid"])
    def test_pointer_and_cycle(self):
        self.assertEqual(pointer_tokens("#/channels/a~1b"),["channels","a/b"])
        with self.assertRaises(ValueError):
            pointer_tokens("#/channels/a~2b")
        with self.assertRaises(ValueError):
            dereference({"a":{"$ref":"#/a"}},{"$ref":"#/a"})
