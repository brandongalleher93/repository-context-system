"""Optional structural checks for explicitly selected RCS inputs."""
import argparse
import hashlib
import json
import io
import os
import re
import stat
import sys
import tempfile
import unicodedata
from pathlib import Path

INDEX = "rcs-index.tsv"
CONFIG = "rcs.json"
MIB = 1024 * 1024


def bounded(path, limit):
    require(path.stat().st_size <= limit, "file size limit exceeded")
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit, "file size limit exceeded")
    return data


def require(ok, why):
    if not ok:
        raise ValueError(why)


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate JSON key")
    return result


def strings(values):
    return isinstance(values, list) and all(type(v) is str and v.strip() for v in values)


def portable_parts(name, *, relative):
    """Use the same grammar before any host-specific path parsing."""
    require(isinstance(name, str) and len(name) <= 1024 and name.isprintable()
            and name == unicodedata.normalize("NFC", name)
            and not re.search(r'[\\:"<>|*?#%]', name), "unsafe path")
    parts = name.split("/")
    require(len(parts) <= 64, "path limit exceeded")
    for i, part in enumerate(parts):
        if relative and part == ".." and i + 1 < len(parts):
            continue
        stem = part.partition(".")[0].rstrip().upper()
        require(part and not part.endswith((" ", ".")) and part.casefold() != ".git"
                and not re.fullmatch(r"CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|(?:LPT|COM)[1-9¹²³]", stem),
                "unsafe path component")
    return parts


def resolve(root, name, parent=None, *, output=False, scans=None):
    """Walk exact entries under a trusted, stable local root, including before .."""
    parts = portable_parts(name, relative=parent is not None)
    folder = root if parent is None else parent
    for i, part in enumerate(parts):
        if part == "..":
            require(folder != root, "path escapes root")
            folder = folder.parent
            continue
        last = i == len(parts) - 1
        matches = []
        with os.scandir(folder) as entries:
            for position, entry in enumerate(entries):
                require(position < 10000, "directory limit exceeded")
                if scans is not None:
                    require(next(scans, None) is not None, "directory scan budget exceeded")
                if unicodedata.normalize("NFC", entry.name).casefold() == part.casefold():
                    matches.append(folder / entry.name)
        if output and last and not matches:
            return folder / part
        require(len(matches) == 1 and unicodedata.normalize("NFC", matches[0].name) == part,
                f"missing, ambiguous or wrong case: {name}")
        path = matches[0]
        info = path.lstat()
        require(not stat.S_ISLNK(info.st_mode)
                and not (getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)
                and not os.path.ismount(path), "indirect path")
        if last:
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "expected unaliased regular file")
            require(output or path != root / INDEX, "generated input")
            return path
        require(stat.S_ISDIR(info.st_mode), "expected directory")
        folder = path


def publish(dest, data):
    """Close before linking on Windows. No overwrite or copy fallback."""
    require(not os.path.lexists(dest), "index already exists")
    staged = tempfile.NamedTemporaryFile(dir=dest.parent, delete=False)
    try:
        with staged:
            staged.write(data)
        os.link(staged.name, dest)
    finally:
        os.unlink(staged.name)


def fields(obj, required, optional=""):
    keys = set(required.split())
    require(isinstance(obj, dict) and keys <= obj.keys() <= keys.union(optional.split()),
            f"expected {required} (optional {optional})")
    for key, value in obj.items():
        if key not in {"docs", "statuses", "budget", "refs", "edges", "index", "evidence"}:
            require(type(value) is str and value.strip(), f"empty or invalid {key}")


def validate(root, mode, pair=None):
    require(sys.version_info >= (3, 11), "Python 3.11+ required")
    require(sys.platform in ("linux", "darwin", "win32") and root.is_dir(), "unsupported environment")
    require(mode in ("check", "create", "audit") and (mode == "audit") == bool(pair),
            "audit requires --pair OLD COPY, forbidden for other modes")
    scans = iter(range(2_000_000))

    def lookup(name, parent=None, *, output=False):
        return resolve(root, name, parent, output=output, scans=scans)

    config = json.loads(bounded(lookup(CONFIG), 65536).decode("utf-8-sig"), object_pairs_hook=unique)
    fields(config, "docs", "statuses budget index")
    docs = config["docs"]
    statuses = config.get("statuses", {})
    require(strings(docs) and 0 < len(docs) <= 128 and isinstance(statuses, dict), "invalid docs/statuses")
    require(all(k in ("decision", "milestone", "requirement", "risk") and strings(v) and v
                for k, v in statuses.items()), "invalid status dictionary")
    budget = config.get("budget")
    if "budget" in config:
        require(type(budget) is int and budget > 0, "invalid byte budget")
    require(type(config.get("index", False)) is bool, "invalid index flag")
    if mode == "create":
        require(config.get("index"), "index disabled")
    records, references, errors, seen = {}, [], [], set()

    evidence_left = 64 * MIB
    docs_left = 8 * MIB

    def evidence(item, location):
        nonlocal evidence_left
        fields(item, "path locator sha256", "commit")
        if "commit" in item:
            require(re.fullmatch("[a-f0-9]{40}|[a-f0-9]{64}", item["commit"]), "invalid provenance")
        source = lookup(item["path"])
        require(source != root / CONFIG and item["path"] not in docs,
                "cite independent source")
        require(re.fullmatch("[a-f0-9]{64}", item["sha256"]), "invalid revision")
        match = re.fullmatch(r"L([1-9][0-9]{0,7})(?:-L([1-9][0-9]{0,7}))?", item["locator"])
        require(match, "invalid evidence locator")
        first, last = int(match[1]), int(match[2] or match[1])
        data = bounded(source, min(8 * MIB, evidence_left))
        evidence_left -= len(data)
        lines = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        count = lines.count(b"\n") + int(bool(lines) and not lines.endswith(b"\n"))
        require(first <= last <= count, "unavailable evidence range")
        if hashlib.sha256(data).hexdigest() != item["sha256"]:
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
            outgoing = set()
            for edge in row["edges"]:
                fields(edge, "to relation confidence", "evidence")
                edge_key = edge["relation"], edge["to"]
                require(edge_key not in outgoing, "duplicate outbound relationship")
                outgoing.add(edge_key)
                require(edge["confidence"] in ("verified", "inferred", "unknown", "stale"), "invalid edge")
                if edge["confidence"] != "verified":
                    print(location, edge["confidence"], "edge requires review")
                certain = edge["confidence"] == "verified"
                require(not certain or (verified and "evidence" in edge), "unsupported edge")
                if "evidence" in edge:
                    evidence(edge["evidence"], location)
                references.append((location, edge["to"], "entity", certain))
        else:
            required = "kind id status"
            if kind == "decision":
                required += " decision context alternatives rationale tradeoffs consequences revisit"
            fields(row, required, "refs milestone")
            require(row["status"] in statuses.get(kind, []), "unknown kind/status")
            if "milestone" in row:
                references.append((location, row["milestone"], "milestone", False))
        require(strings(row.get("refs", [])), "invalid refs")
        references.extend((location, ref, None, False) for ref in row.get("refs", []))
        key = row["id"]
        require(re.fullmatch("[A-Za-z0-9_-]+", key) and key not in records, "invalid or duplicate ID")
        require(len(records) < 4096 and len(references) <= 16384, "record or reference limit exceeded")
        records[key] = row, location

    for name in docs:
        path = lookup(name)
        require(name.endswith(".md") and name not in seen, "expected distinct canonical Markdown paths")
        seen.add(name)
        data = bounded(path, min(MIB, docs_left))
        docs_left -= len(data)
        print(name, len(data), "bytes", "over advisory budget" if budget and len(data) > budget else "")
        fence = None
        lines = io.StringIO(data.decode("utf-8-sig"), newline=None)
        for number, line in enumerate(lines, 1):
            line = line.rstrip("\n")
            loc = f"{name}:{number}"
            require(len(line) <= 65536, f"{loc} line limit exceeded")
            if fence:
                if re.fullmatch(fence[0] + "{" + str(len(fence)) + ",}", line.strip()):
                    fence = None
                continue
            if match := re.match(r"^ *(\x60{3,}|~{3,})", line):
                print(loc, "fenced example skipped")
                fence = match[1]
            elif line.startswith("@rcs "):
                print("record", loc)
                try:
                    record(json.loads(line[5:], object_pairs_hook=unique), loc)
                except ValueError as exc:
                    raise ValueError(f"{loc} {exc}") from exc
            elif line.lstrip().startswith("@rcs"):
                raise ValueError(f"{loc} unsupported directive")
            else:
                targets = re.findall(r"\]\(([^()]*)\)", line)
                if line.count("](") != len(targets) or re.search(
                        r"\]\s*\[|^ *\[.*\]:|<(?:a|img)\b|\]\s+\(", line, re.I):
                    raise ValueError(f"{loc} unsupported link")
                for target in targets:
                    if target.startswith(("https://", "http://")):
                        print(loc, "external URL skipped")
                    else:
                        try:
                            lookup(target, path.parent)
                        except ValueError as exc:
                            raise ValueError(f"{loc} {exc}") from exc
        require(not fence, "unclosed code fence")

    for loc, key, kind, certain in references:
        require(re.fullmatch("[A-Za-z0-9_-]+", key), f"{loc} malformed reference")
        target, _ = records.get(key, ({}, None))
        if not target or (kind and target["kind"] != kind) or (
                certain and target.get("verification") != "verified"):
            errors.append(f"{loc} unresolved or incompatible ID {key}")
    if pair:
        original, copy = (lookup(name) for name in pair)
        require(not original.samefile(copy), "audit needs two distinct files")
        if bounded(original, 8 * MIB) != bounded(copy, 8 * MIB):
            errors.append("migration byte mismatch")
        else:
            print("copy bytes match")
        print("manual audit required: consumers, semantic parity, rollback and approval")

    # Finish required coverage before returning ordinary violations or publishing.
    if config.get("index"):
        require(records, "no IDs to index")
        rows = [f"{key}\t{row['kind']}\t{loc}\n" for key, (row, loc) in sorted(records.items())]
        data = ("# Generated by RCS: ID\tkind\tsource\n" + "".join(rows)).encode("utf8")
        dest = lookup(INDEX, output=True)
        if mode == "create":
            require(hasattr(os, "link") and not os.path.lexists(dest), "index exists or link unavailable")
        elif not dest.exists() or dest.stat().st_size != len(data) or bounded(dest, len(data)) != data:
            errors.append(f"missing or stale {INDEX}")
    if errors:
        print(*sorted(errors), sep="\n")
        return 1
    if mode == "create":
        publish(dest, data)
    print("checked configured subset only; other Markdown, prose, evidence meaning and approvals unchecked")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("mode", choices=["check", "create", "audit"], nargs="?", default="check")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--pair", nargs=2, metavar=("OLD", "COPY"))
    args = parser.parse_args()
    try:
        raise SystemExit(validate(args.root.resolve(strict=True), args.mode, args.pair))
    except OSError as exc:
        print("incomplete: filesystem error", exc.errno)
        raise SystemExit(2)
    except (ValueError, RuntimeError, MemoryError) as exc:
        print("incomplete:", str(exc) if str(exc).isprintable() else ascii(str(exc)))
        raise SystemExit(2)
