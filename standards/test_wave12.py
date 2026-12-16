import json
import unittest
from bounded_json import check_json, finite_float
from validate import schema2020
from workflow_policy import check_workflow,parse_workflow
from pathlib import Path

class Wave12Tests(unittest.TestCase):
    def test_numeric_overflow(self):
        for raw in ("1e999","-1e999"):
            with self.assertRaisesRegex(ValueError,"Nonfinite"):
                json.loads(raw,parse_float=finite_float)
        with self.assertRaisesRegex(ValueError,"Nonfinite"):
            schema2020(True,float("inf"))

    def test_instance_data_is_not_schema(self):
        self.assertTrue(schema2020(True,{"$ref":"https://example.invalid","$schema":"literal data"})["valid"])

    def test_instance_depth_and_node_bounds(self):
        node=0
        for _ in range(65):
            node=[node]
        with self.assertRaisesRegex(ValueError,"complexity"):
            schema2020(True,node)
        with self.assertRaisesRegex(ValueError,"complexity"):
            check_json([0]*100001)

    def test_cyclic_python_value(self):
        node=[]
        node.append(node)
        with self.assertRaisesRegex(ValueError,"complexity"):
            check_json(node)

    def test_staged_platform_policy(self):
        root=Path(__file__).resolve().parents[1]
        doc=parse_workflow((root/".github/workflows/ci.yml").read_bytes())
        self.assertTrue(check_workflow(doc)["valid"])
        doc["jobs"]["desktop-windows"].pop("needs")
        self.assertFalse(check_workflow(doc)["valid"])
