import contextlib
import hashlib
import io
import json
import os
import runpy
import stat
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

CLI = Path(__file__).resolve().with_name("rcs.py")
PILOT = runpy.run_path(str(CLI))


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
            "@rcs " + json.dumps(row) + "\n" for row in self.rows), encoding="utf8")

    def check(self, expected=0, mode=None, *args):
        result = subprocess.run([sys.executable, "-I", str(CLI),
                                 *([mode] if mode else []), *args, "--root", self.root],
                                capture_output=True, encoding="utf8", timeout=15, cwd=self.root.parent)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_audit(self):
        old = self.root / "State file.md"
        copy = self.docs / "copy.md"
        copy.write_bytes(old.read_bytes())
        args = ("audit", "--pair", old.name, "services/copy.md")
        self.assertIn("manual audit required", self.check(0, *args))
        copy.write_bytes(b"changed")
        self.assertIn("byte mismatch", self.check(1, *args))
        self.check(2, "audit")
        self.check(2, "audit", "--pair", old.name, old.name)
        self.check(2, "audit", "--pair", old.name, "../outside")
        self.check(2, "create", *args[1:])
        self.assertEqual(copy.read_bytes(), b"changed")
        self.assertFalse((self.root / "rcs-index.tsv").exists())

    def test_incomplete_precedes_violation(self):
        self.config["index"] = True
        self.rows[1]["milestone"] = "missing"
        self.save()
        self.check(1)
        (self.root / "rcs-index.tsv").mkdir()
        self.assertIn("regular file", self.check(2))
        self.check(2, "create")

    def test_resource_limits(self):
        with mock.patch.object(sys, "platform", "unknown"), self.assertRaises(ValueError):
            PILOT["validate"](self.root, "check")
        with self.assertRaises(ValueError):
            PILOT["resolve"](self.root, "AGENTS.md", scans=iter(()))
        self.save("x" * 65537)
        self.assertIn("line limit", self.check(2))
        with (self.root / "api.py").open("wb") as source:
            source.truncate(8 * 1024 * 1024 + 1)
        self.save()
        self.assertIn("size limit", self.check(2))
        (self.root / "rcs.json").write_bytes(b" " * 65537)
        self.assertIn("size limit", self.check(2))

    def test_evidence_ranges(self):
        proof = self.rows[2]["evidence"]
        for locator in ("L0", "L2", "L2-L1", "L1-L2", "read", "L1 extra"):
            proof["locator"] = locator
            self.save()
            self.check(2)
        data = b"one\r\ntwo\r\n"
        (self.root / "store.py").write_bytes(data)
        proof.update(locator="L1-L2", sha256=hashlib.sha256(data).hexdigest(), commit="1"*40)
        self.save()
        self.check()
        proof["commit"] = "HEAD"
        self.save()
        self.check(2)

    def test_canonical_edges(self):
        edges = self.rows[-1]["edges"]
        edges[0]["confidence"] = "stale"
        self.save()
        self.assertIn("stale edge", self.check())
        edges.append(edges[0])
        self.save()
        self.assertIn("duplicate outbound", self.check(2))
        edges.pop()
        edges[0]["direction"] = "inbound"
        self.save()
        self.check(2)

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
        for path in ["../../outside", "../agents.md", "/etc/passwd", "absent", "#anchor",
                     "../.git/config", "../services/../missing", "../api.py/../api.py",
                     "CON.txt", "../rcs-index.tsv", ".", ""]:
            self.save("[x](" + path + ")")
            self.check(2)

    def test_case_collision(self):
        other = self.root / "agents.md"
        if other.exists():
            self.skipTest("case-insensitive volume")
        other.touch()
        self.assertIn("ambiguous", self.check(2))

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
        self.assertEqual([row.split(b"\t")[0] for row in first.splitlines()[1:]],
                         [b"D1", b"M1", b"api", b"store", b"web"])
        self.assertNotIn(b"\r", first)
        index.write_bytes(first)
        self.check(2, "create")
        self.assertEqual(first, index.read_bytes())
        self.save("extra line\n[root](../AGENTS.md)")
        self.assertIn("stale", self.check(1))
        self.save("[input](../rcs-index.tsv)")
        self.assertIn("generated input", self.check(2))


    def test_portable_grammar(self):
        for bad in ["/a", "C:/a", "C:a", "//host/share", r"\\host\share", r"dir\a",
                    "a:b", "a.", "a ", "a\t", "a\x00", ".GIT/config", "a//b", "./a",
                    "a/../b", "%2e%2e/a", "a?b", "a#b", "a|b", "a*", "NUL", "aux.md",
                    "Com1.log", "lpt².txt", "conout$", "prn .txt", "e\u0301.md"]:
            with self.subTest(path=bad), self.assertRaises(ValueError):
                PILOT["portable_parts"](bad, relative=False)

    def test_unicode_bom_and_line_endings(self):
        name = "Café 資料.md"
        self.config["docs"].append(name)
        self.save(f"[read](../{name})")
        # Simulate a filesystem returning decomposed entries.
        path = self.root / name.replace("é", "e\u0301")
        path.write_bytes(b"\xef\xbb\xbf@rcs {}\r\n")
        self.assertIn(name + ":1", self.check(2))
        path.write_bytes(b"\xef\xbb\xbf[back](AGENTS.md)\r\n")
        self.assertIn(name, self.check())
        path.write_bytes(b"\xff")
        self.check(2)

    def test_no_side_effects(self):
        self.save("[outside](https://example.invalid)\n```sh\ntouch surprise\n```")
        def snapshot():
            return {f: (f.stat().st_mtime_ns, f.read_bytes() if f.is_file() else None)
                    for f in self.root.parent.rglob("*")}
        before = snapshot()
        out = self.check()
        self.assertIn("external URL skipped", out)
        self.assertEqual(out, self.check(mode="check"))
        self.assertEqual(before, snapshot())

    def test_inert_content(self):
        self.save("[outside](https://example.invalid)\n```sh\ntouch surprise\n```")
        with (mock.patch("socket.socket", side_effect=AssertionError),
              mock.patch("socket.getaddrinfo", side_effect=AssertionError),
              mock.patch("subprocess.Popen", side_effect=AssertionError),
              mock.patch("os.system", side_effect=AssertionError),
              contextlib.redirect_stdout(io.StringIO())):
            self.assertEqual(PILOT["validate"](self.root, "check"), 0)

    def test_reparse_attribute(self):
        info = mock.Mock(st_mode=stat.S_IFDIR, st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT)
        with mock.patch.object(Path, "lstat", return_value=info):
            with self.assertRaisesRegex(ValueError, "indirect"):
                PILOT["resolve"](self.root, "services/CONTEXT.md")

    def test_bad_config(self):
        config = self.root / "rcs.json"
        for raw in ['{}', '[]', '{', '{"docs":[],"docs":["AGENTS.md"]}',
                    '{"docs":["AGENTS.md"],"index":"AGENTS.md"}',
                    '{"docs":["AGENTS.md"],"budget":true}',
                    '{"docs":["AGENTS.md"],"status":{}}',
                    '{"docs":["AGENTS.md","AGENTS.md"]}']:
            with self.subTest(raw=raw):
                config.write_text(raw)
                self.check(2)

    def test_records(self):
        for line in ['@rcs {', '@rcs []', '@rcs {"id":"x","id":"y"}', ' @rcs {}',
                     '@rcs', '@rcs {"kind":"milestone","id":"M2","status":"active","typo":"x"}',
                     '[broken](a(b))', '<img src="missing">', '~~~', '[bad](a\n.md)']:
            with self.subTest(line=line):
                self.save(line)
                self.assertIn("CONTEXT.md", self.check(2))
        self.save("~~~~md\n@rcs {}\n~~~\n[broken](bad)\n~~~~")
        self.assertIn("fenced example skipped", self.check())

    def test_forward_and_cross_document_ids(self):
        self.config["statuses"].update(requirement=["approved"], risk=["open"])
        self.rows.append(dict(kind="risk", status="open", id="K1", refs=["R1"]))
        self.save()
        state = self.root / "State file.md"
        state.write_text('@rcs {"kind":"requirement","id":"R1","status":"approved","refs":["K1"]}')
        self.check()
        state.write_text('@rcs {"kind":"requirement","id":"K1","status":"approved"}')
        self.assertIn("duplicate", self.check(2))
        self.rows[-1]["refs"] = ["K1\n"]
        state.write_text("plain text")
        self.save()
        self.assertIn("malformed reference", self.check(2))

    def test_unverified_targets(self):
        target = self.rows[2]
        del target["evidence"]
        self.save()
        self.check(2)
        target.update(verification="stale")
        self.save()
        self.assertIn("incompatible", self.check(1))
        self.rows[3]["edges"][0] = dict(to="store", confidence="unknown", relation="imports")
        for reality in ("planned", "retired", "unknown"):
            target.update(reality=reality, verification="unverified")
            self.save()
            self.assertIn("review sources", self.check())

    def test_independent_edge_proof(self):
        edge = self.rows[-1]["edges"][0]
        edge["evidence"] = dict(edge["evidence"], sha256="0"*64)
        self.save()
        self.assertIn("stale evidence", self.check(1))
        for key, value in [("locator", ""), ("sha256", "bad"), ("path", "AGENTS.md"),
                           ("path", "rcs.json"), ("path", "../secret"), ("path", "missing")]:
            edge["evidence"] = dict(self.rows[-1]["evidence"], **{key: value})
            self.save()
            self.check(2)

    def test_symlink_boundaries(self):
        outside = self.root.parent / "outside"
        outside.write_text("protected")
        self.config["index"] = True
        self.save()
        index = self.root / "rcs-index.tsv"
        try:
            index.symlink_to(outside)
        except OSError as exc:
            self.skipTest(f"symlinks unavailable: {exc}")
        self.check(2, "create")
        self.assertEqual(outside.read_text(), "protected")
        index.unlink()
        (self.root / "alias").symlink_to(self.root.parent, target_is_directory=True)
        self.save("[alias](../alias/outside)")
        self.assertIn("indirect path", self.check(2))
        self.save()
        for name in ("api.py", "State file.md", "rcs.json"):
            path = self.root / name
            data = path.read_bytes()
            path.unlink()
            path.symlink_to(outside)
            self.assertIn("indirect path", self.check(2, "create"))
            path.unlink()
            path.write_bytes(data)
        self.assertFalse(index.exists())

    def test_hardlinks(self):
        os.link(self.root / "api.py", self.root.parent / "other")
        self.assertIn("unaliased", self.check(2))

    @unittest.skipUnless(hasattr(os, "mkfifo"), "requires FIFO support")
    def test_special_file(self):
        os.mkfifo(self.root / "pipe")
        self.save("[pipe](../pipe)")
        self.assertIn("regular file", self.check(2))

    def test_failed_publication(self):
        dest = self.root / "rcs-index.tsv"
        before = set(self.root.iterdir())
        with mock.patch.object(os, "link", side_effect=OSError("unsupported")):
            with self.assertRaises(OSError):
                PILOT["publish"](dest, b"index")
        self.assertEqual(before, set(self.root.iterdir()))
        self.config["index"] = True
        self.save()
        (self.root / "api.py").write_text("changed")
        self.check(1, "create")
        self.assertFalse(dest.exists())

    def test_publish_collision(self):
        dest = self.root / "rcs-index.tsv"
        link = os.link

        def compete(src, target):
            dest.write_bytes(b"someone else's file")
            link(src, target)

        with mock.patch.object(os, "link", side_effect=compete):
            with self.assertRaises(FileExistsError):
                PILOT["publish"](dest, b"index")
        self.assertEqual(dest.read_bytes(), b"someone else's file")

    def test_index_reserved_name(self):
        self.config["index"] = True
        self.save()
        alias = self.root / "RCS-INDEX.tsv"
        alias.write_text("manual")
        self.check(2, "create")
        self.assertEqual(alias.read_text(), "manual")
        alias.unlink()
        self.rows = []
        self.save()
        self.assertIn("no IDs", self.check(2, "create"))


if __name__ == "__main__":
    unittest.main()
