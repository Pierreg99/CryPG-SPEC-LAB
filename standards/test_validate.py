import unittest
from google.protobuf import descriptor_pb2
from validate import schema2020, openapi, graphql_contract, yaml_json, xml_xsd, protobuf_message, pairs
from pathlib import Path
import json

class StandardsTests(unittest.TestCase):
    def test_jsonschema_composition(self):
        schema = {"$schema":"https://json-schema.org/draft/2020-12/schema",
                  "$defs":{"positive":{"type":"integer","minimum":1}},
                  "type":"object","properties":{"x":{"$ref":"#/$defs/positive"}},
                  "required":["x"],"unevaluatedProperties":False}
        self.assertTrue(schema2020(schema, {"x":2})["valid"])
        self.assertFalse(schema2020(schema, {"x":0})["valid"])
        self.assertFalse(schema2020(schema, {"x":2,"extra":True})["valid"])
    def test_jsonschema_conditionals(self):
        s={"if":{"const":"x"},"then":{"minLength":2},"else":{"type":"string"}}
        self.assertFalse(schema2020(s,"x")["valid"])
        self.assertTrue(schema2020(s,"xx")["valid"])
    def test_remote_and_duplicates_rejected(self):
        for key in ["$ref","$dynamicRef"]:
            with self.assertRaises(ValueError):
                schema2020({key:"https://example.invalid/a"},1)
        with self.assertRaises(ValueError):
            pairs([("a",1),("a",2)])
    def test_openapi_valid(self):
        doc=json.loads((Path(__file__).parent.parent/"examples/openapi.json").read_text())
        self.assertTrue(openapi(doc)["valid"])
    def test_openapi_invalid(self):
        doc={"openapi":"3.1.0","info":{"title":"x","version":"1"},"paths":{"/x":{"get":{"responses":{"200":{}}}}}}
        with self.assertRaises(Exception):
            openapi(doc)
        with self.assertRaises(ValueError):
            openapi({"$ref":"file:///etc/passwd"})
        with self.assertRaises(ValueError):
            openapi({"components":{"schemas":{"x":{"$id":"https://example.invalid/x","$ref":"#"}}}})
    def test_graphql(self):
        self.assertTrue(graphql_contract("type Query { name: String! }","{ name }")["valid"])
        self.assertFalse(graphql_contract("type Query { name: String! }","{ missing }")["valid"])
    def test_yaml(self):
        self.assertEqual(yaml_json(b"a: [1, true]"),{"a":[1,True]})
        for bad in [b"a: 1\na: 2",b"a: &x [1]\nb: *x",b"a: !!python/object:foo {}",b"a: .nan"]:
            with self.assertRaises(Exception):
                yaml_json(bad)
    def test_xml(self):
        xsd=b'<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"><xs:element name="count" type="xs:integer"/></xs:schema>'
        self.assertTrue(xml_xsd(xsd,b"<count>2</count>")["valid"])
        self.assertFalse(xml_xsd(xsd,b"<count>x</count>")["valid"])
        with self.assertRaises(ValueError):
            xml_xsd(xsd,b'<!DOCTYPE count [<!ENTITY x SYSTEM "file:///etc/passwd">]><count>&x;</count>')
        with self.assertRaises(ValueError):
            xml_xsd(b'<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"><xs:include schemaLocation="file:///tmp/foo.xsd"/></xs:schema>',b"<count/>")
    def test_protobuf(self):
        file=descriptor_pb2.FileDescriptorProto(name="demo.proto",package="demo",syntax="proto3")
        msg=file.message_type.add(name="Spec")
        msg.field.add(name="id",number=1,label=1,type=9)
        data=descriptor_pb2.FileDescriptorSet(file=[file]).SerializeToString()
        result=protobuf_message(data,"demo.Spec",{"id":"one"})
        self.assertEqual(result["roundtrip"],{"id":"one"})
        self.assertGreater(result["bytes"],0)
        with self.assertRaises(Exception):
            protobuf_message(data,"demo.Spec",{"unknown":"one"})
        with self.assertRaises(ValueError):
            protobuf_message(b"","demo.Spec",{})
if __name__=="__main__":
    unittest.main()
