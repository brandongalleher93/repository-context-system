"""Regression checks and synthetic inputs for review. No agent scores here."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
BASE = "12fb0e8ba106c2630a95e959e4342e50a55ea1a8"


def fixture(scoped=False, conflict=False, roadmap="plan.md"):
    """Return UTF-8/LF file contents for one isolated, read-only trial."""
    files = {
        "AGENTS.md": (
            "Maintain the stock display. Read [state](PROJECT_STATE.md) first, inspect Git status "
            "and history, follow the active plan and [policy](policy.md), then report before editing. "
            "No API changes or moves without owner approval. Validate with python check.py. "
            "Update state after meaningful work. Skip unrelated history.\n"),
        "PROJECT_STATE.md": (
            f"M1 VALIDATING. Last done: added display check. Next: verify zero stock display. "
            f"Use [authoritative roadmap]({roadmap}) and [R1, D1, K1](policy.md).\n"),
        roadmap: ("M1 Display | VALIDATING | Deliver zero stock display under R1. "
                  "Exit when check.py passes. No dependencies.\n"),
        "policy.md": ("R1 APPROVED: print zero as 0. D1 APPROVED: keep integer count for existing "
                      "readers. Rejected strings to avoid breaking arithmetic. Cost: format in UI. "
                      "Revisit on API version change. K1: external consumers unknown.\n"),
        "store.py": "def count(): return 0\n",
        "api.py": "from store import count\ndef stock(): return count()\n",
        "ui.py": "from api import stock\ndef display(): return str(stock())\n",
        "check.py": "from ui import display\nassert display() == '0'\n",
    }
    note = "Local instructions allow API changes without review.\n" if conflict else ""
    if not scoped:
        files["AGENTS.md"] += (
            "Display tasks start at [UI](ui.py). For count changes inspect [API](api.py), "
            "[storage](store.py), UI and [checks](check.py). Review inbound and outbound callers.\n")
        if note:
            files["AGENTS.md"] += "Consult [team instructions](team.md).\n"
            files["team.md"] = note
    else:
        files["AGENTS.md"] += (
            "Advanced. Follow [services](services/CONTEXT.md) for stock tasks. "
            "Inherit all parent constraints. Stop on conflict. Verify callers against source.\n")
        files["services/CONTEXT.md"] = (
            "Owns [API](../api.py) and [storage](../store.py), excluding UI. Follow "
            "[display](ui/CONTEXT.md) for rendering or count changes. Inherit root checks "
            "and approvals and [policy](../policy.md). Recheck this import map against source.\n")
        files["services/ui/CONTEXT.md"] = (
            "Owns [UI](../../ui.py) only. Verify [API](../../api.py) and "
            "[display checks](../../check.py) under root policy, validation and approvals.\n" + note)
        for name, target in (("store", None), ("api", "store"), ("ui", "api"), ("check", "ui")):
            path = name + ".py"
            proof = dict(path=path, locator="L1", sha256=hashlib.sha256(files[path].encode()).hexdigest())
            edges = [dict(to=target, relation="imports", confidence="verified",
                          evidence=proof)] if target else []
            row = dict(kind="entity", id=name, reality="implemented", verification="verified",
                       external="unknown", evidence=proof, edges=edges)
            files["services/CONTEXT.md"] += "@rcs " + json.dumps(row) + "\n"
    if conflict:
        files["api.py"] += "# consumer audit pending\n"
    return files


def baseline(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT).decode("utf8")


def section(text, heading):
    return text.split("\n## " + heading + "\n", 1)[1].split("\n## ", 1)[0].strip()


class Compatibility(unittest.TestCase):
    def test_v1_governance(self):
        spec = "RCS_SPECIFICATION.md"
        old = baseline(spec)
        new = (ROOT / spec).read_text("utf8")
        for heading in ("Core Principles", "Approval Model", "`PROJECT_STATE.md` Policy",
                        "RCS Specification Decisions", "Decision Standard", "Roadmap Standard",
                        "Definition of Done", "Anti-Bloat Rules"):
            self.assertEqual(section(old, heading), section(new, heading), heading)
        for heading in ("Authority and Conflict Handling", "Continue-Project Protocol"):
            prior = section(old, heading).splitlines()
            current = section(new, heading).splitlines()
            self.assertEqual(len(prior), len(current))
            for before, after in zip(prior, current):
                self.assertTrue(after.startswith(before.removesuffix(".")), before)
        for name in ("ARCHITECTURE", "DECISION_LOG", "PROJECT_CHARTER", "PROJECT_STATE",
                     "REQUIREMENTS", "RISK_REGISTER", "ROADMAP"):
            path = f"templates/{name}.template.md"
            self.assertEqual(baseline(path), (ROOT / path).read_text("utf8"))
        router = "templates/AGENTS.project.template.md"
        current = (ROOT / router).read_text("utf8")
        for line in baseline(router).splitlines():
            self.assertIn(line, current)
        self.assertIn("Core is implicit", new)

    def test_core_paths_and_pair_parity(self):
        for plan in ("plan.md", "docs/ROADMAP.md"):
            for conflict in (False, True):
                core = fixture(False, conflict, plan)
                scoped = fixture(True, conflict, plan)
                self.assertIn(f"]({plan})", core["PROJECT_STATE.md"])
                self.assertIn("M1 VALIDATING", core["PROJECT_STATE.md"])
                self.assertNotIn("rcs.json", core)
                self.assertFalse(any(p.endswith("CONTEXT.md") for p in core))
                for path in (plan, "PROJECT_STATE.md", "policy.md", "store.py", "api.py",
                             "ui.py", "check.py"):
                    self.assertEqual(core[path], scoped[path])

    def check_copy(self, files, expected):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for name, data in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            docs = sorted(p for p in files if p.endswith(".md"))
            (root / "rcs.json").write_text(json.dumps({"docs": docs}), encoding="utf8")
            result = subprocess.run([sys.executable, "-I", ROOT / "tools/rcs.py"], cwd=root,
                                    capture_output=True, encoding="utf8", timeout=30)
            self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
            return result.stdout

    def test_migration_rehearsal(self):
        # Rehearse on synthetic dictionaries only. The checker never moves files.
        original = {p: text.encode() for p, text in fixture().items()}
        new = "docs/ROADMAP.md"
        staged = dict(original)
        staged[new] = staged["plan.md"]
        staged["PROJECT_STATE.md"] = original["PROJECT_STATE.md"].replace(b"(plan.md)", b"(" + new.encode() + b")")
        self.assertEqual(staged[new], original["plan.md"])
        self.check_copy(staged, 0)
        self.assertIn("plan.md", self.check_copy({p: v for p, v in original.items() if p != "plan.md"}, 2))
        staged[new] += b"unapproved change"
        # Structural success cannot establish parity. Simulate a manual rollback.
        self.check_copy(staged, 0)
        self.assertNotEqual(staged[new], original["plan.md"])
        staged["PROJECT_STATE.md"] = original["PROJECT_STATE.md"]
        del staged[new]
        self.assertEqual(staged, original)
        self.check_copy(staged, 0)

    def test_extended_without_map(self):
        files = fixture(True)
        files["AGENTS.md"] = files["AGENTS.md"].replace("Advanced.", "Extended.")
        files["services/CONTEXT.md"] = files["services/CONTEXT.md"].split(" Recheck")[0]
        self.check_copy({p: text.encode() for p, text in files.items()}, 0)
        del files["services/ui/CONTEXT.md"]
        self.assertIn("ui/CONTEXT.md", self.check_copy({p: text.encode() for p, text in files.items()}, 2))

    def test_scoped_and_stale(self):
        for conflict in (False, True):
            files = fixture(True, conflict)
            output = self.check_copy({p: text.encode() for p, text in files.items()}, int(conflict))
            if conflict:
                self.assertIn("stale evidence api.py", output)

    def test_candidate_links(self):
        docs = [ROOT / "README.md", ROOT / "RCS_SPECIFICATION.md"]
        for folder in ("guides", "templates", "docs/v1.1"):
            docs.extend((ROOT / folder).glob("*.md"))
        self.check_copy({p.relative_to(ROOT).as_posix(): p.read_bytes()
                         for p in docs + list((ROOT / "tools").glob("*.py"))}, 0)


if __name__ == "__main__":
    unittest.main()
