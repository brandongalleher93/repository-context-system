import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class Pilot(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        self.root.mkdir()
        self.docs = self.root / "services"
        self.docs.mkdir()
        (self.root / "AGENTS.md").write_text("Read [state](State file.md), then [services](services/CONTEXT.md)")
        (self.root / "State file.md").write_text("Active M1")
        self.config = dict(docs=["AGENTS.md", "State file.md", "services/CONTEXT.md"],
                           statuses={"milestone": ["active"], "decision": ["proposed"]}, budget=10)
        self.rows = [dict(kind="milestone", id="M1", status="active"),
                     dict(kind="decision", id="D1", status="proposed", milestone="M1",
                          decision="keep field", context="API change", alternatives="rename",
                          rationale="existing readers", tradeoffs="older naming",
                          consequences="retain tests", revisit="consumer retirement")]
        for name, code, target in [("store", "def read(): return 1", None),
                                   ("api", "from store import read", "store"),
                                   ("web", "from api import read", "api")]:
            path = name + ".py"
            (self.root / path).write_bytes(code.encode())
            proof = dict(path=path, locator="L1", sha256=hashlib.sha256(code.encode()).hexdigest())
            edges = [] if not target else [dict(to=target, relation="imports", confidence="verified",
                                                evidence=proof)]
            self.rows.append(dict(kind="entity", id=name, reality="implemented", verification="verified",
                                  external="unknown", evidence=proof, edges=edges, refs=["D1"]))
        self.save()

    def save(self, link="[root](../AGENTS.md)"):
        (self.root / "rcs.json").write_text(json.dumps(self.config))
        (self.docs / "CONTEXT.md").write_text(link + "\n" + "".join(
            "@rcs " + json.dumps(row) + "\n" for row in self.rows))

    def check(self, expected=0, mode="check"):
        result = subprocess.run([sys.executable, "-I", str(Path(__file__).with_name("rcs.py")),
                                 mode, "--root", self.root], capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_integrity(self):
        self.assertIn("over advisory", self.check())
        for row, field, value, status in [(0, "status", "done", 2), (1, "rationale", "", 2),
                                          (1, "milestone", "api", 1), (1, "id", "M1", 2),
                                          (2, "refs", ["missing"], 1), (3, "reality", "planned", 2)]:
            old = self.rows[row][field]
            self.rows[row][field] = value
            self.save()
            self.check(status)
            self.rows[row][field] = old
        del self.rows[-1]["edges"][0]["evidence"]
        self.save()
        self.check(2)
        self.rows[-1]["edges"][0]["confidence"] = "inferred"
        self.save()
        self.check()
        (self.root / "api.py").write_text("changed")
        self.assertIn("stale evidence", self.check(1))

    def test_paths(self):
        outside = self.root.parent / "outside"
        outside.write_text("protected")
        (self.root / "alias").symlink_to(outside)
        for path in ["../../outside", "../alias", "../agents.md", "/etc/passwd", "absent", "#anchor"]:
            self.save("[x](" + path + ")")
            self.check(2)
        self.save()
        (self.root / "agents.md").touch()
        self.check(2)

    def test_coverage(self):
        self.save("```md\n[example](missing)\n```")
        self.check()
        self.save("[unknown][target]")
        self.assertIn("unsupported link", self.check(2))
        self.save()
        (self.root / "State file.md").unlink()
        self.assertIn("State file.md", self.check(2))
        (self.root / "rcs.json").unlink()
        self.assertIn("rcs.json", self.check(2))

    def test_index(self):
        self.check(2, "create")
        self.config["index"] = True
        self.save()
        index = self.root / "rcs-index.tsv"
        self.check(1)
        self.assertFalse(index.exists())
        self.check(0, "create")
        self.check()
        first = index.read_bytes()
        index.unlink()
        self.check(0, "create")
        self.assertEqual(first, index.read_bytes())
        index.write_text("human")
        self.check(1)
        self.check(2, "create")
        self.assertEqual(index.read_text(), "human")
        index.unlink()
        index.symlink_to(self.root / "AGENTS.md")
        self.check(2, "create")


if __name__ == "__main__":
    unittest.main()
