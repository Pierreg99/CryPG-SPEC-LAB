import json
from pathlib import Path
import tempfile
import subprocess
import unittest
from spec_import import import_spec, normalize
from workflow_policy import parse_workflow, check_workflow
ROOT=Path(__file__).resolve().parents[1]
SPEC={"id":"normalize-test","version":"1.0.0","requirements":[{"id":"REQ-1","text":"Test","acceptance":"Check"}]}
YAML=b"id: normalize-test\nversion: '1.0.0'\nrequirements:\n  - id: REQ-1\n    text: Test\n    acceptance: Check\n"

class Wave06Tests(unittest.TestCase):
    def test_normalization_equivalence(self):
        self.assertEqual(normalize(json.dumps(SPEC).encode(),"json"),normalize(YAML,"yaml"))
    def test_bad_normalization(self):
        for data,kind in [(b'{"x":1,"x":2}',"json"),(b'{"x":NaN}',"json"),(b'{"x":9007199254740992}',"json"),(b'a: &x [1]\nb: *x',"yaml"),(b'[]',"json")]:
            with self.assertRaises(ValueError):
                normalize(data,kind)
    def test_import_persistent_reopen(self):
        with tempfile.TemporaryDirectory() as tmp:
            db=Path(tmp)/"local.db"
            result=import_spec(YAML,"yaml",db)
            self.assertEqual(result["result"]["key"],"normalize-test@1.0.0")
            p=subprocess.run(["node","src/cli.mjs","registry-get",str(db),"normalize-test","1.0.0"],cwd=ROOT,capture_output=True,timeout=10,check=True)
            self.assertEqual(json.loads(p.stdout)["spec"],SPEC)
            with self.assertRaises(ValueError):
                import_spec(YAML,"yaml",db)
    def test_invalid_spec_cannot_persist(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                import_spec(b'{"id":"bad"}',"json",Path(tmp)/"invalid.db")
    def test_current_workflow_passes_policy(self):
        result=check_workflow(parse_workflow((ROOT/".github/workflows/ci.yml").read_bytes()))
        self.assertTrue(result["valid"],result)
    def test_unsafe_workflow(self):
        doc={"on":{"pull_request_target":{}},"permissions":"write-all","jobs":{"x":{"runs-on":"ubuntu-latest","timeout-minutes":99,"steps":[{"uses":"unknown/action@main"}]}}}
        self.assertFalse(check_workflow(doc)["valid"])
    def test_yaml_on_and_duplicate(self):
        self.assertEqual(parse_workflow(b"on: {push: {}}")["on"],{"push":{}})
        with self.assertRaises(ValueError):
            parse_workflow(b"on: {}\non: {}")
