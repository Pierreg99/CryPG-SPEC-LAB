import unittest
from protocols import asyncapi_document, mcp_definition, mcp_tool_arguments, schema

class ProtocolTests(unittest.TestCase):
    def meta(self):
        return {"io.modelcontextprotocol/clientCapabilities":{},
                "io.modelcontextprotocol/protocolVersion":"2026-07-28"}
    def test_asyncapi_versions(self):
        for version in ("3.0.0","3.1.0"):
            self.assertTrue(asyncapi_document({"asyncapi":version,"info":{"title":"demo","version":"1.0.0"}})["valid"])
    def test_asyncapi_invalid_and_external(self):
        self.assertFalse(asyncapi_document({"asyncapi":"3.1.0","info":{"title":"demo"}})["valid"])
        with self.assertRaises(ValueError):
            asyncapi_document({"asyncapi":"3.0.0","info":{"title":"demo","version":"1"},"channels":{"x":{"$ref":"https://example.invalid/x"}}})
        with self.assertRaises(ValueError):
            asyncapi_document({"asyncapi":"2.6.0"})
    def test_mcp_request(self):
        request={"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"_meta":self.meta(),"name":"echo","arguments":{"value":"x"}}}
        self.assertTrue(mcp_definition("CallToolRequest",request)["valid"])
        self.assertTrue(mcp_definition("ClientRequest",request)["valid"])
        self.assertFalse(mcp_definition("CallToolRequest",{**request,"method":"tools/list"})["valid"])
        self.assertFalse(mcp_definition("CallToolRequest",{**request,"params":{"_meta":{},"name":"echo"}})["valid"])
    def test_mcp_tool_contract(self):
        tool={"name":"echo","inputSchema":{"type":"object","properties":{"value":{"type":"string"}},"required":["value"],"additionalProperties":False}}
        self.assertTrue(mcp_definition("Tool",tool)["valid"])
        self.assertTrue(mcp_tool_arguments(tool,{"value":"x"})["valid"])
        self.assertFalse(mcp_tool_arguments(tool,{"value":1})["valid"])
        self.assertFalse(mcp_tool_arguments(tool,{"value":"x","extra":0})["valid"])
        self.assertFalse(mcp_definition("Tool",{"name":"echo","inputSchema":{"type":"string"}})["valid"])
    def test_mcp_response_and_unknown_definition(self):
        message={"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","content":[{"type":"text","text":"ok"}]}}
        self.assertTrue(mcp_definition("CallToolResultResponse",message)["valid"])
        self.assertFalse(mcp_definition("CallToolResultResponse",{"jsonrpc":"2.0","id":1,"result":{}})["valid"])
        with self.assertRaises(ValueError):
            mcp_definition("NotARealDefinition",{})
    def test_pinned_schema_inventory(self):
        self.assertIn("CallToolRequest",schema("mcp-2026-07-28")["$defs"])
        self.assertIn("properties",schema("asyncapi-3.0.0"))
