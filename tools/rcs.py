"""Optional structural checks for explicitly selected RCS inputs."""
import argparse
import hashlib
import json
import os
import re
import tempfile
import unicodedata
from pathlib import Path

INDEX = "rcs-index.tsv"
CONFIG = "rcs.json"


def require(ok, why):
    if not ok:
        raise ValueError(why)


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate JSON key")
    return result


def strings(values):
    return isinstance(values, list) and all(type(v) is str and v.strip() for v in values)


def resolve(root, name, parent=Path("."), output=False):
    """Walk exact directory entries. Never normalize away an unchecked component."""
    require(type(name) is str and not re.search(r'[\\:#?%\x00-\x1f]', name), "unsafe path")
    parts = list(parent.parts)
    components = name.split("/")
    fold = lambda s: unicodedata.normalize("NFC", s).casefold()
    for i, part in enumerate(components):
        if part == ".." and parts and i < len(components) - 1:
            parts.pop()
            continue
        require(part and not part.endswith((" ", ".")) and fold(part) != ".git", "unsafe path")
        folder = root.joinpath(*parts)
        matches = [p.name for p in folder.iterdir() if fold(p.name) == fold(part)]
        if output and not matches and i == len(components) - 1:
            return folder / part
        require(matches == [part], f"missing, ambiguous or wrong case: {name}")
        parts.append(part)
        path = root.joinpath(*parts)
        require(not path.is_symlink() and not os.path.ismount(path), "indirect path")
        if i < len(components) - 1:
            require(path.is_dir(), "expected directory")
    require(path.is_file() and (output or path != root / INDEX), "invalid input")
    return path


def fields(obj, required, optional=""):
    keys = set(required.split())
    require(isinstance(obj, dict) and keys <= obj.keys() <= keys.union(optional.split()),
            f"expected {required} (optional {optional})")
    for key, value in obj.items():
        if key not in {"docs", "statuses", "budget", "refs", "edges", "index", "evidence"}:
            require(type(value) is str and value.strip(), f"empty or invalid {key}")


def validate(root, mode):
    require(os.name == "posix", "requires POSIX filesystem semantics")
    config = json.loads(resolve(root, CONFIG).read_text("utf8"), object_pairs_hook=unique)
    fields(config, "docs", "statuses budget index")
    docs = config["docs"]
    statuses = config.get("statuses", {})
    require(strings(docs) and docs and isinstance(statuses, dict), "invalid docs/statuses")
    require(all(k in ("decision", "milestone", "requirement", "risk") and strings(v) and v
                for k, v in statuses.items()), "invalid status dictionary")
    budget = config.get("budget")
    if "budget" in config:
        require(type(budget) is int and budget > 0, "invalid byte budget")
    require(type(config.get("index", False)) is bool, "invalid index flag")
    records, references, errors, seen = {}, [], [], set()

    def evidence(item, location):
        fields(item, "path locator sha256")
        source = resolve(root, item["path"])
        require(source != root / CONFIG and source.relative_to(root).as_posix() not in docs,
                "cite independent source")
        require(re.fullmatch("[a-f0-9]{64}", item["sha256"]), "invalid revision")
        if hashlib.sha256(source.read_bytes()).hexdigest() != item["sha256"]:
            errors.append(f"{location} stale evidence {item['path']}")

    def record(row, location):
        require(isinstance(row, dict), "expected record")
        kind = row.get("kind")
        if kind == "entity":
            fields(row, "kind id reality verification external edges", "evidence refs")
            require(row["reality"] in ("implemented", "planned", "retired", "unknown")
                    and row["verification"] in ("verified", "stale", "unverified")
                    and isinstance(row["edges"], list), "invalid entity")
            verified = row["verification"] == "verified"
            if verified:
                require(row["reality"] == "implemented" and "evidence" in row, "unverified reality")
            else:
                print(location, row["verification"], "review sources")
            if "evidence" in row:
                evidence(row["evidence"], location)
            for edge in row["edges"]:
                fields(edge, "to relation confidence", "evidence")
                require(edge["confidence"] in ("verified", "inferred", "unknown"), "invalid edge")
                certain = edge["confidence"] == "verified"
                require(not certain or (verified and "evidence" in edge), "unsupported edge")
                if "evidence" in edge:
                    evidence(edge["evidence"], location)
                references.append((location, edge["to"], "entity", certain))
        else:
            extra = " decision context alternatives rationale tradeoffs consequences revisit" if kind == "decision" else ""
            fields(row, "kind id status" + extra, "refs milestone")
            require(row["status"] in statuses.get(kind, []), "unknown kind/status")
            if "milestone" in row:
                references.append((location, row["milestone"], "milestone", False))
        require(strings(row.get("refs", [])), "invalid refs")
        references.extend((location, ref, None, False) for ref in row.get("refs", []))
        key = row["id"]
        require(re.fullmatch("[A-Za-z0-9_-]+", key) and key not in records, "invalid or duplicate ID")
        records[key] = row, location

    for name in docs:
        path = resolve(root, name)
        require(name.endswith(".md") and path.relative_to(root).as_posix() == name
                and name not in seen, "expected distinct canonical Markdown paths")
        seen.add(name)
        data = path.read_bytes()
        print(name, len(data), "bytes", "over advisory budget" if budget and len(data) > budget else "")
        fence = None
        for number, line in enumerate(data.decode("utf8").splitlines(), 1):
            loc = f"{name}:{number}"
            if fence:
                if re.fullmatch(fence[0] + "{" + str(len(fence)) + ",}", line.strip()):
                    fence = None
                continue
            if match := re.match(r"^ *(\x60{3,}|~{3,})", line):
                fence = match[1]
            elif line.startswith("@rcs "):
                print("record", loc)
                record(json.loads(line[5:], object_pairs_hook=unique), loc)
            elif line.lstrip().startswith("@rcs"):
                raise ValueError(f"{loc} unsupported directive")
            else:
                for target in re.findall(r"\]\(([^()]*)\)", line):
                    if target.startswith(("https://", "http://")):
                        print(loc, "external URL skipped")
                    else:
                        resolve(root, target, path.relative_to(root).parent)
                if line.count("](") != len(re.findall(r"\]\(([^()]*)\)", line)) or re.search(
                        r"\]\[|^ *\[.*\]:", line):
                    raise ValueError(f"{loc} unsupported link")
        require(not fence, "unclosed code fence")

    for loc, key, kind, certain in references:
        target, _ = records.get(key, ({}, None))
        if not target or (kind and target["kind"] != kind) or (
                certain and target.get("verification") != "verified"):
            errors.append(f"{loc} unresolved or incompatible ID {key}")
    if errors:
        print(*sorted(errors), sep="\n")
        return 1
    if config.get("index"):
        require(records, "no IDs to index")
        data = ("# Generated by RCS: ID\tkind\tsource\n" + "".join(
            f"{key}\t{row['kind']}\t{loc}\n" for key, (row, loc) in sorted(records.items())
        )).encode()
        dest = resolve(root, INDEX, output=True)
        if mode == "create":
            with tempfile.NamedTemporaryFile(dir=root) as tmp:
                tmp.write(data)
                tmp.flush()
                os.link(tmp.name, dest)
        elif not dest.exists() or dest.read_bytes() != data:
            print("missing or stale", INDEX)
            return 1
    else:
        require(mode != "create", "index disabled")
    print("checked configured subset only; prose, evidence meaning and approvals unchecked")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["check", "create"], nargs="?", default="check")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    try:
        raise SystemExit(validate(args.root.resolve(strict=True), args.mode))
    except (OSError, ValueError, RecursionError) as exc:
        print("incomplete:", exc)
        raise SystemExit(2)
