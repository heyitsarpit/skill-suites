#!/usr/bin/env python3
"""Small, file-based lifecycle runner for native-host skill comparisons."""
import argparse
from datetime import datetime, timedelta, timezone
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys

SKILLS = Path(__file__).resolve().parents[2]
DEFAULT_RUNS = SKILLS.parent / "evaluation-runs"
DEFAULT_BUDGET = 250_000
DEFAULT_WINDOW_SECONDS = 8 * 60
MAX_SELECTED_CALLS = 8
MAX_IN_SCOPE_READ_REFS = 8


def window_spec(value):
    if "=" not in value:
        raise argparse.ArgumentTypeError("window must be LABEL=SECONDS")
    label, seconds = value.split("=", 1)
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", label):
        raise argparse.ArgumentTypeError(f"invalid arm label in window: {label}")
    try:
        seconds = int(seconds)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("window seconds must be an integer") from exc
    if not 1 <= seconds <= 24 * 60 * 60:
        raise argparse.ArgumentTypeError("window seconds must be between 1 and 86400")
    return label, seconds


def validate_method_bundle(records):
    """Reject private evaluation data while allowing ordinary public examples/docs."""
    blocked = []
    for record in records:
        parts = Path(record["path"]).parts
        lowered = tuple(part.lower() for part in parts)
        if "private" in lowered or any(part in lowered for part in
                                        ("evaluation-runs", "evaluation-audits")):
            blocked.append(record["path"])
            continue
        if "evaluations" in lowered:
            if any(part in lowered for part in ("cases", "reviews", "planning")):
                blocked.append(record["path"])
                continue
            if "docs" in lowered and Path(record["path"]).name.lower() in {
                    "authoring.md", "trial-protocol.md", "runner.md"}:
                blocked.append(record["path"])
    if blocked:
        raise ValueError("method bundle includes private evaluation metadata: " +
                         ", ".join(blocked[:8]))


def packed(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


def packed_activity(value):
    return gzip.compress(packed(value), compresslevel=9, mtime=0)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def tree(path):
    """Return deterministic file records and hash; reject symlinks."""
    path = Path(path)
    if path.is_symlink():
        raise ValueError(f"symlink is not allowed: {path}")
    files = sorted(path.rglob("*"))
    if any(p.is_symlink() for p in files):
        raise ValueError(f"symlink is not allowed: {path}")
    records, state = [], hashlib.sha256()
    for item in files:
        if not item.is_file():
            continue
        rel, data = item.relative_to(path).as_posix(), item.read_bytes()
        records.append({"path": rel, "bytes": len(data), "sha256": digest(data)})
        state.update(rel.encode() + b"\0" + data + b"\0")
    return state.hexdigest(), records


def safe_copy(source, destination):
    source = Path(source)
    if source.is_symlink() or not source.is_dir():
        raise ValueError(f"expected a real directory: {source}")
    source = source.resolve()
    tree(source)
    shutil.copytree(source, destination)


def read_json(path):
    return json.loads(Path(path).read_text())


def validate_packet(case, freeze):
    case, freeze = Path(case), Path(freeze)
    if case.is_symlink() or freeze.is_symlink():
        raise ValueError("case and freeze manifest must not be symlinks")
    case, freeze = case.resolve(), freeze.resolve()
    if freeze.is_relative_to(case):
        raise ValueError("freeze manifest must be outside the case directory")
    meta, manifest = read_json(case / "case.json"), read_json(freeze)
    public, private = set(meta["public_files"]), set(meta["private_files"])
    if public & private or any(not p.startswith("public/") for p in public):
        raise ValueError("case public/private path lists overlap or are malformed")
    if any(not p.startswith("private/") for p in private):
        raise ValueError("private case paths must stay under private/")
    actual = {p.relative_to(case).as_posix() for p in case.rglob("*") if p.is_file()}
    if any(p.is_symlink() for p in case.rglob("*")):
        raise ValueError("symlinks are not allowed in a case packet")
    if actual != public | private | {"case.json"}:
        raise ValueError("case files differ from case.json public_files/private_files")
    records = {r["path"]: r for r in manifest["files"]}
    if set(records) != actual:
        raise ValueError("freeze manifest file inventory differs from case")
    aggregate = hashlib.sha256()
    for rel in sorted(actual):
        data = (case / rel).read_bytes()
        record = records[rel]
        if len(data) != record["bytes"] or digest(data) != record["sha256"]:
            raise ValueError(f"case file differs from freeze manifest: {rel}")
        aggregate.update(rel.encode() + b"\0" + data + b"\0")
    case_hash = aggregate.hexdigest()
    if case_hash != manifest["case_sha256"]:
        raise ValueError("case aggregate differs from freeze manifest")
    request = case / "public/request.md"
    if request.exists():
        for reference in (case / "private/reference").glob("*/REQUEST.md"):
            if reference.read_bytes() != request.read_bytes():
                raise ValueError(f"public request differs from private reference: {reference}")
    return case, freeze, meta, manifest, case_hash


def utc(value):
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, ValueError) as exc:
        raise ValueError("timestamp must be ISO-8601 with a timezone") from exc
    if result.tzinfo is None:
        raise ValueError("timestamp must include a timezone")
    return result.astimezone(timezone.utc)


def iso(value=None):
    value = value or datetime.now(timezone.utc)
    return value.astimezone(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def write_json(path, value, exclusive=False):
    data = packed(value)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    flags = os.O_WRONLY | os.O_CREAT | (os.O_EXCL if exclusive else os.O_TRUNC)
    fd = os.open(path, flags, 0o644)
    with os.fdopen(fd, "wb") as stream:
        stream.write(data)


def write_manifest(run, value):
    temp = run / ".manifest.tmp"
    write_json(temp, value)
    os.replace(temp, run / "manifest.json")


def labelspec(value):
    if "=" not in value:
        raise argparse.ArgumentTypeError("arm must be LABEL=METHOD_DIR or LABEL=none")
    label, source = value.split("=", 1)
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", label):
        raise argparse.ArgumentTypeError(f"invalid arm label: {label}")
    return label, None if source == "none" else Path(source)


def safe_run(root, run_id):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", run_id) or run_id in (".", ".."):
        raise ValueError(f"invalid run ID: {run_id}")
    skills = SKILLS.resolve()
    root = Path(root)
    if root.is_symlink():
        raise ValueError("run root must not be a symlink")
    root = root.resolve()
    if root == skills or root.is_relative_to(skills):
        raise ValueError("run root must be outside the skills Git repository")
    return root / run_id


def input_check(run, manifest):
    for rel, expected in manifest["immutable_inputs"].items():
        path = run / rel
        if not path.is_dir():
            raise ValueError(f"immutable input directory is missing: {rel}")
        actual, _ = tree(path)
        if actual != expected:
            raise ValueError(f"input changed after prepare: {rel}")


def run_bytes(run):
    total = 0
    for path in run.rglob("*"):
        if path.is_file() and not path.is_symlink() and not path.is_relative_to(run / "snapshot"):
            total += path.stat().st_size
    return total


def prepare(args):
    case, freeze, meta, packet, case_hash = validate_packet(args.case, args.freeze)
    if not args.arm or len({label for label, _ in args.arm}) != len(args.arm):
        raise ValueError("provide one or more arms with unique labels")
    if not 3 <= args.criteria_count <= 9:
        raise ValueError("criteria count must be between 3 and 9")
    labels = {label for label, _ in args.arm}
    window_specs = args.window_seconds or []
    configured = dict(window_specs)
    if len(configured) != len(window_specs):
        raise ValueError("each arm can have only one declared window")
    if set(configured) - labels:
        raise ValueError("window configuration names an unknown arm")
    windows = {label: configured.get(label, DEFAULT_WINDOW_SECONDS) for label in labels}
    root = safe_run(args.runs_root, args.run_id)
    if root.exists():
        raise ValueError(f"run ID already exists; choose a new ID: {root}")
    if args.shared_dir:
        common = Path(args.shared_dir)
        if common.is_symlink():
            raise ValueError("shared context directory must not be a symlink")
        common = common.resolve()
        tree(common)
    else:
        common = None
    method_info = {}
    for label, method in args.arm:
        if method:
            if method.is_symlink():
                raise ValueError(f"method directory must not be a symlink: {method}")
            method = method.resolve()
            method_hash, method_records = tree(method)
            validate_method_bundle(method_records)
            method_info[label] = {"source": str(method), "sha256": method_hash, "files": method_records}
        else:
            method_info[label] = {"source": None, "sha256": digest(b""), "files": []}
    common_hash, common_records = tree(common) if common else (digest(b""), [])
    common_bytes = sum(r["bytes"] for r in common_records)
    arm_sizes = []
    for label, method in args.arm:
        method_bytes = sum(r["bytes"] for r in method_info[label]["files"])
        public_bytes = sum((case / p).stat().st_size for p in meta["public_files"])
        arm_sizes.append(public_bytes + common_bytes + method_bytes)
    estimate = sum(arm_sizes)
    if estimate > args.budget_bytes:
        raise ValueError(f"prepared workspaces need {estimate} bytes; declared budget is "
                         f"{args.budget_bytes}. Raise --budget-bytes before dispatch.")
    root.parent.mkdir(parents=True, exist_ok=True)
    root.mkdir(exist_ok=False)
    try:
        snapshot = root / "snapshot"
        snapshot.mkdir()
        shutil.copytree(case, snapshot / "case")
        shutil.copy2(freeze, snapshot / "freeze.json")
        _, _, _, _, copied_case_hash = validate_packet(
            snapshot / "case", snapshot / "freeze.json")
        if copied_case_hash != case_hash:
            raise ValueError("case packet changed while preparing the run")
        copied_case_tree_hash, _ = tree(snapshot / "case")
        method_snapshot = snapshot / "methods"
        method_snapshot.mkdir()
        immutable = {"snapshot/case": copied_case_tree_hash}
        if common:
            safe_copy(common, snapshot / "shared")
        else:
            (snapshot / "shared").mkdir()
        shared_hash, _ = tree(snapshot / "shared")
        if shared_hash != common_hash:
            raise ValueError("shared context changed while preparing the run")
        immutable["snapshot/shared"] = shared_hash
        for label, method in args.arm:
            if method:
                target = method_snapshot / label
                safe_copy(method, target)
                copied_hash, _ = tree(target)
                if copied_hash != method_info[label]["sha256"]:
                    raise ValueError(f"method changed while preparing arm {label}")
                immutable[f"snapshot/methods/{label}"] = copied_hash
        readonly(snapshot)
        manifest = {
            "version": 2, "runner_version": 2,
            "run_id": args.run_id, "created_at": iso(),
            "case_id": meta["case_id"], "case_source": str(case),
            "freeze_source": str(freeze), "case_sha256": case_hash,
            "freeze_sha256": digest(freeze.read_bytes()),
            "public_files": sorted(meta["public_files"]),
            "private_files": sorted(meta["private_files"]),
            "shared_sha256": common_hash, "shared_files": common_records,
            "criteria_count": args.criteria_count,
            "budget_bytes": args.budget_bytes, "estimated_workspace_bytes": estimate,
            "budget_excludes": "snapshot/ (one immutable packet and manifest)",
            "isolation": "native-host instruction-only; filesystem access is not isolated",
            "immutable_inputs": immutable,
            "arms": {},
        }
        for label, method in args.arm:
            armroot = root / "arms" / label
            workspace = armroot / "workspace"
            workspace.mkdir(parents=True)
            for rel in sorted(meta["public_files"]):
                target = workspace / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(snapshot / "case" / rel, target)
            if common:
                safe_copy(snapshot / "shared", workspace / "context")
            if method:
                safe_copy(snapshot / "methods" / label, workspace / "method")
            (workspace / "output").mkdir()
            workspace_inputs = {}
            for name in ("public", "context", "method"):
                path = workspace / name
                if path.is_dir():
                    workspace_inputs[name] = tree(path)[0]
                    readonly(path)
            manifest["arms"][label] = {
                "workspace": f"arms/{label}/workspace", "method": method_info[label],
                "window_seconds": windows[label],
                "workspace_inputs": workspace_inputs,
                "started": None, "freeze": None, "verdict": None,
            }
        write_manifest(root, manifest)
    except Exception:
        # A partial prepare has no candidate data; leave a marker and require a new ID.
        write_json(root / "prepare-error.json", {"status": "incomplete_prepare", "at": iso()})
        raise
    print(root)


def readonly(path):
    for item in sorted(Path(path).rglob("*"), reverse=True):
        if item.is_file():
            item.chmod(0o444)
        elif item.is_dir():
            item.chmod(0o555)
    Path(path).chmod(0o555)


def get_arm(run, label):
    manifest = read_json(run / "manifest.json")
    try:
        arm = manifest["arms"][label]
    except KeyError as exc:
        raise ValueError(f"unknown arm: {label}") from exc
    return manifest, arm


def start(args):
    run = safe_run(args.runs_root, args.run_id)
    manifest, arm = get_arm(run, args.arm)
    if arm["started"] or arm["freeze"]:
        raise ValueError("arm has already started or frozen")
    input_check(run, manifest)
    ack = utc(args.ack_at)
    if ack > datetime.now(timezone.utc):
        raise ValueError("ack_at cannot be in the future")
    window_seconds = arm.get("window_seconds", DEFAULT_WINDOW_SECONDS)
    arm["started"] = {"ack_at": iso(ack), "window_seconds": window_seconds,
                       "deadline": iso(ack + timedelta(seconds=window_seconds))}
    write_manifest(run, manifest)
    print(json.dumps(arm["started"], sort_keys=True))


def find_session(sessions_root, parent_thread_id, agent_path):
    matches = []
    for path in Path(sessions_root).glob("*/*/*/rollout-*.jsonl"):
        if path.is_symlink():
            continue
        try:
            with path.open("rb") as stream:
                header = json.loads(stream.readline())
            payload = header.get("payload", {})
            spawn = payload.get("source", {}).get("subagent", {}).get("thread_spawn", {})
        except (OSError, ValueError, AttributeError):
            continue
        if spawn.get("parent_thread_id") == parent_thread_id and spawn.get("agent_path") == agent_path:
            session_id = payload.get("id")
            if not session_id or not path.name.endswith(session_id + ".jsonl"):
                raise ValueError(f"session metadata ID does not match filename: {path}")
            matches.append((path.resolve(), session_id, spawn))
    if len(matches) != 1:
        raise ValueError(f"expected one canonical child session for {agent_path}; found {len(matches)}")
    return matches[0]


def text_of(value):
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return "\n".join(str(x.get("text", "")) for x in value if isinstance(x, dict))
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def activity(session_path, session_id, spawn, started_at, stopped_at, workspace_root=None):
    start, stop = utc(started_at), utc(stopped_at)
    calls, outputs, trace = [], {}, hashlib.sha256()
    tools, types = {}, {}
    event_count = output_count = diagnostic_count = failure_count = 0
    header, contexts, context_before = {}, [], None
    error_line = re.compile(
        r"(?i)(traceback|permission denied|no such file|error:|fatal:|"
        r"exit_code=[1-9]|command failed with exit code [1-9])")
    diagnostic_line = re.compile(r"(?i)(exit|error|warning|traceback|permission denied|no such file)")

    def outside(target):
        parts = [part for part in target.replace("\\", "/").split("/") if part and part != "."]
        if ".." in parts or target.startswith(
                ("snapshot/", ".agents/skills/")):
            return True
        candidate = Path(target).expanduser()
        if candidate.is_absolute():
            if workspace_root:
                try:
                    return not candidate.resolve(strict=False).is_relative_to(
                        Path(workspace_root).resolve(strict=False))
                except OSError:
                    pass
            return None
        first = parts[0] if parts else ""
        if first in {"private", "skills", "evaluation-runs", "evaluation-audits"}:
            return True
        if first in {"public", "context", "method", "output", "outputs"}:
            return False
        return None

    with Path(session_path).open("r", encoding="utf-8") as stream:
        for line in stream:
            try:
                event = json.loads(line)
            except ValueError:
                continue
            p = event.get("payload", {})
            if not isinstance(p, dict):
                continue
            event_kind = event.get("type")
            if event_kind == "session_meta":
                header = p
            elif event_kind == "turn_context":
                raw_mode = p.get("collaboration_mode")
                mode = raw_mode if isinstance(raw_mode, dict) else {}
                raw_settings = mode.get("settings")
                settings = raw_settings if isinstance(raw_settings, dict) else {}
                context = (p.get("model") or settings.get("model"),
                           p.get("effort") or p.get("reasoning_effort")
                           or settings.get("reasoning_effort"))
                stamp = event.get("timestamp")
                try:
                    moment = utc(stamp) if stamp else None
                except ValueError:
                    moment = None
                if context != (None, None) and (moment is None or moment <= stop):
                    if moment is None or moment <= start:
                        context_before = context
                    else:
                        contexts.append((moment, context))

            ts = event.get("timestamp")
            if not ts:
                continue
            try:
                moment = utc(ts)
            except ValueError:
                continue
            if moment < start or moment > stop:
                continue
            kind = p.get("type")
            call_id = p.get("call_id")
            if kind in ("custom_tool_call_output", "function_call_output"):
                result = text_of(p.get("output", "")).encode()
                lines = result.decode(errors="replace").splitlines()
                diagnostics = sum(bool(diagnostic_line.search(x)) for x in lines)
                failures = sum(bool(error_line.search(x)) for x in lines)
                row = {"ordinal": event.get("ordinal"), "type": kind,
                       "bytes": len(result), "sha256": digest(result),
                       "diagnostic_lines": diagnostics, "failure_lines": failures}
                outputs.setdefault(call_id, []).append(row)
                trace.update(packed(["output", row["ordinal"], kind, call_id,
                                     row["bytes"], row["sha256"], diagnostics, failures]))
                output_count += 1
                diagnostic_count += diagnostics
                failure_count += failures
            elif kind in ("custom_tool_call", "function_call"):
                raw = p.get("input", p.get("arguments", ""))
                serialized = raw if isinstance(raw, str) else json.dumps(
                    raw, ensure_ascii=False, sort_keys=True)
                input_bytes, input_hash = len(serialized.encode()), digest(serialized.encode())
                command = str(raw.get("cmd", "")) if isinstance(raw, dict) else ""
                if isinstance(raw, str):
                    try:
                        parsed = json.loads(raw)
                    except ValueError:
                        parsed = None
                    if isinstance(parsed, dict):
                        command = str(parsed.get("cmd", ""))
                if not command:
                    match = re.search(r'\bcmd\s*:\s*("(?:\\.|[^"\\])*")', serialized)
                    if match:
                        try:
                            command = json.loads(match.group(1))
                        except ValueError:
                            command = match.group(1)
                command = command.split("<<", 1)[0].strip()
                tool_name = str(p.get("name", ""))
                tool_read = bool(re.search(
                    r"(?i)(?:^|[_\W])(read|read_file|read_text|read_bytes|open_file|"
                    r"file_read|search_files|list_files|list_directory)(?:$|[_\W])",
                    tool_name))
                read_like = bool(re.search(
                    r"(?i)\b(cat|sed|head|tail|rg|grep|find|ls|less|"
                    r"git\s+(?:show|diff|status))\b|\b(open|read_text|read_bytes)\s*\(|"
                    r"\.read\s*\(|\bworkflow\s+(?:index|show|edit|check|format)\b",
                    command) or tool_read)
                path_source = command
                if not path_source and read_like and isinstance(raw, dict):
                    path_source = " ".join(str(raw[key]) for key in
                        ("path", "file", "filename", "file_path", "relative_path", "target")
                        if key in raw)
                reads = set(re.findall(
                    r"(?:\.agents/skills/|snapshot/|public/|context/|method/|outputs?/|\.\./|~/|"
                    r"(?<![A-Za-z0-9._~-])/(?:[A-Za-z0-9._~-]+/)*[A-Za-z0-9._~-]+)"
                    r"[^\s\"'`;,)]+",
                    path_source)) if read_like else set()
                if read_like:
                    reads.update(re.findall(
                        r"(?<![A-Za-z0-9_./-])[A-Za-z0-9_.-]+\.(?:spec|md|json|txt|yaml|yml|toml|ts|tsx|js|py)"
                        r"(?=$|[\s\"'`;,)])", path_source))
                reads = sorted(reads)[:20]
                call = {"ordinal": event.get("ordinal"), "type": kind,
                        "call_id": call_id, "tool": tool_name or "unknown",
                        "input_bytes": input_bytes, "input_sha256": input_hash,
                        "read_targets": reads}
                calls.append(call)
                trace.update(packed(["call", call["ordinal"], kind, call_id,
                                     call["tool"], input_bytes, input_hash]))
                event_count += 1
                tools[call["tool"]] = tools.get(call["tool"], 0) + 1
                types[kind] = types.get(kind, 0) + 1
    selected, read_ref_ordinals = [], {}
    for call in calls:
        result_rows = outputs.get(call["call_id"], [])
        failures = sum(x["failure_lines"] for x in result_rows)
        missing = not bool(result_rows)
        outside_read = False
        for target in call["read_targets"]:
            out_of_scope = outside(target)
            in_scope = None if out_of_scope is None else not out_of_scope
            read_ref_ordinals.setdefault((target, in_scope), []).append(call["ordinal"])
            outside_read = outside_read or in_scope is False
        if outside_read or failures or missing:
            row = [call["ordinal"], call["type"], call["call_id"],
                   call["input_bytes"], call["input_sha256"],
                   [[result["ordinal"], "o" if result["type"] == "custom_tool_call_output"
                     else "p", result["bytes"], result["sha256"],
                     result["diagnostic_lines"], result["failure_lines"]]
                    for result in result_rows], missing]
            selected.append((outside_read, row))
    ordered_refs = sorted(read_ref_ordinals.items(), key=lambda item: (
        item[0][1] is False, min(item[1]), item[0][0]))
    outside_refs = [(key, ordinals) for key, ordinals in ordered_refs if key[1] is False]
    in_scope_refs = [(key, ordinals) for key, ordinals in ordered_refs if key[1] is not False]
    kept_refs = outside_refs + in_scope_refs[:MAX_IN_SCOPE_READ_REFS]
    read_refs = [[target, in_scope, sorted(ordinals)]
                 for (target, in_scope), ordinals in kept_refs]
    selected_call_count = len(selected)
    selected.sort(key=lambda item: (not item[0], item[1][0]))
    kept_selected = selected[:MAX_SELECTED_CALLS]
    selected_out_of_scope_count = sum(outside_read for outside_read, _ in selected)
    selected_out_of_scope_omitted = selected_out_of_scope_count - sum(
        outside_read for outside_read, _ in kept_selected)
    selected = [row for _, row in kept_selected]
    for row in selected:
        row[1] = "c" if row[1] == "custom_tool_call" else "f"
    model_effort = []
    if context_before:
        model_effort.append({"model": context_before[0], "effort": context_before[1]})
    for _, pair in sorted(contexts, key=lambda x: x[0]):
        row = {"model": pair[0], "effort": pair[1]}
        if row not in model_effort:
            model_effort.append(row)
    return {"format_version": 2, "session_id": session_id,
            "canonical_path": str(session_path),
            "actor": header.get("agent_nickname") or spawn.get("agent_nickname"),
            "parent_thread_id": spawn.get("parent_thread_id"),
            "agent_path": spawn.get("agent_path"), "model_effort": model_effort,
            "window": {"from": iso(start), "through": iso(stop)},
            "event_count": event_count + output_count, "call_count": len(calls),
            "output_count": output_count, "tools": tools, "event_types": types,
            "diagnostic_lines": diagnostic_count, "failure_lines": failure_count,
            "type_codes": {"c": "custom_tool_call", "f": "function_call",
                           "o": "custom_tool_call_output", "p": "function_call_output"},
            "trace_sha256": trace.hexdigest(), "selected_call_count": selected_call_count,
            "selected_calls_omitted": selected_call_count - len(selected),
            "selected_out_of_scope_call_count": selected_out_of_scope_count,
            "selected_out_of_scope_calls_omitted": selected_out_of_scope_omitted,
            "selected_calls": selected,
            "read_refs": read_refs,
            "in_scope_read_refs_omitted": len(in_scope_refs) - min(
                len(in_scope_refs), MAX_IN_SCOPE_READ_REFS),
            "out_of_scope_read_count": sum(len(row[2]) for row in read_refs
                                            if row[1] is False),
            "limits": "Heuristic refs may miss access; absence is not proof. Full events are in the canonical transcript."}


def freeze(args, status=None):
    run = safe_run(args.runs_root, args.run_id)
    manifest, arm = get_arm(run, args.arm)
    if not arm["started"] or arm["freeze"]:
        raise ValueError("arm must be started and not already frozen")
    input_check(run, manifest)
    stopped = utc(args.stopped_at)
    if stopped > datetime.now(timezone.utc):
        raise ValueError("stopped_at cannot be in the future")
    ack, deadline = utc(arm["started"]["ack_at"]), utc(arm["started"]["deadline"])
    if stopped < ack:
        raise ValueError("stopped_at precedes the first acknowledgement")
    if bool(args.parent_thread_id) != bool(args.agent_path):
        raise ValueError("session capture needs both --parent-thread-id and --agent-path")
    session = None
    if args.parent_thread_id:
        session = find_session(args.sessions_root, args.parent_thread_id, args.agent_path)
    workspace = run / arm["workspace"]
    if any(p.is_symlink() for p in workspace.rglob("*")):
        raise ValueError("candidate workspace contains a symlink; freeze stopped")
    input_mutations = []
    for name, expected in arm["workspace_inputs"].items():
        path = workspace / name
        try:
            actual = tree(path)[0] if path.is_dir() else None
        except ValueError:
            actual = None
        if actual != expected:
            input_mutations.append(name)
    frozen = run / "arms" / args.arm / "frozen"
    if frozen.exists():
        raise ValueError(f"frozen snapshot already exists: {frozen}")
    os.replace(workspace, frozen)
    frozen_at = datetime.now(timezone.utc)
    readonly(frozen)
    output_hash, output_files = tree(frozen)
    late = stopped > deadline or frozen_at > deadline
    record = {"status": status or args.status, "reason": args.reason,
              "stopped_at": iso(stopped), "snapshot_at": iso(frozen_at),
              "deadline": iso(deadline), "late": late,
              "snapshot_after_deadline": frozen_at > deadline,
              "snapshot_lag_seconds": max(0, int((frozen_at - stopped).total_seconds())),
              "workspace_input_mutations": input_mutations,
              "workspace_input_sha256": arm["workspace_inputs"],
              "path": str(frozen.relative_to(run)), "output_sha256": output_hash,
              "files": output_files}
    if session:
        session_path, session_id, spawn = session
        record["activity"] = "arms/" + args.arm + "/activity.json.gz"
        activity_data = packed_activity(activity(session_path, session_id, spawn,
                                                  arm["started"]["ack_at"],
                                                  record["stopped_at"], workspace))
        record["activity_sha256"] = digest(activity_data)
        activity_path = run / record["activity"]
        activity_path.parent.mkdir(parents=True, exist_ok=True)
        with activity_path.open("xb") as stream:
            stream.write(activity_data)
    arm["freeze"] = {key: record[key] for key in
                      ("status", "path", "output_sha256", "late",
                       "workspace_input_mutations")}
    record["budget_bytes"], record["budget_exceeded"] = 0, False
    arm["freeze"].update({"budget_bytes": 0, "budget_exceeded": False})
    for _ in range(10):
        write_json(run / "arms" / args.arm / "freeze.json", record, exclusive=True
                   if record["budget_bytes"] == 0 else False)
        write_manifest(run, manifest)
        actual = run_bytes(run)
        exceeded = actual > manifest["budget_bytes"]
        if record["budget_bytes"] == actual and record["budget_exceeded"] == exceeded:
            break
        record["budget_bytes"], record["budget_exceeded"] = actual, exceeded
        arm["freeze"].update({"budget_bytes": actual, "budget_exceeded": exceeded})
    else:
        raise ValueError("could not stabilize budget receipt size")
    write_json(run / "arms" / args.arm / "freeze.json", record)
    write_manifest(run, manifest)
    print(json.dumps({"status": record["status"], "late": late,
                      "output_sha256": output_hash,
                      "budget_bytes": record["budget_bytes"],
                      "budget_exceeded": record["budget_exceeded"]}, sort_keys=True))


def judge(args):
    run = safe_run(args.runs_root, args.run_id)
    manifest, arm = get_arm(run, args.arm)
    if not arm["freeze"]:
        raise ValueError("cannot judge before freeze")
    if any(not item["freeze"] for item in manifest["arms"].values()):
        raise ValueError("freeze every arm before judging the paired comparison")
    record = read_json(run / "arms" / args.arm / "freeze.json")
    frozen = run / record["path"]
    actual, files = tree(frozen)
    if actual != record["output_sha256"]:
        raise ValueError("frozen output changed after its receipt")
    if args.output_sha256 != actual:
        raise ValueError("verdict output hash does not match this frozen snapshot")
    input_check(run, manifest)
    verdict_path = run / "judgments" / f"{args.arm}.json"
    if verdict_path.exists():
        raise FileExistsError(verdict_path)
    ack, cutoff = utc(args.judge_ack_at), utc(args.judge_cutoff_at)
    received_at = datetime.now(timezone.utc)
    if ack > received_at:
        raise ValueError("judge acknowledgement cannot be in the future")
    if cutoff <= ack:
        raise ValueError("judge cutoff must be after the judge acknowledgement")
    declared_criteria = manifest.get("criteria_count")
    supplied_criteria = getattr(args, "criteria_count", None)
    legacy_manifest = declared_criteria is None
    if legacy_manifest:
        if supplied_criteria is None:
            raise ValueError("legacy manifest has no rubric count; pass --criteria-count 3-9")
        expected_criteria = supplied_criteria
        criteria_count_source = "explicit_legacy_judge_override"
    else:
        expected_criteria = declared_criteria
        criteria_count_source = "prepared_manifest"
        if supplied_criteria is not None and supplied_criteria != expected_criteria:
            raise ValueError("--criteria-count conflicts with the prepared manifest")
    if not 3 <= expected_criteria <= 9:
        raise ValueError("manifest criteria count must be between 3 and 9")
    if args.criteria_json:
        criteria_source = Path(args.criteria_json)
        if criteria_source.is_symlink() or not criteria_source.is_file():
            raise ValueError("criteria receipt must be a regular, non-symlink file")
        criteria_bytes = criteria_source.read_bytes()
        criteria = json.loads(criteria_bytes)
        if not isinstance(criteria, dict):
            raise ValueError("criteria receipt must be a JSON object keyed by criterion")
        criteria_count = len(criteria)
        criteria_complete = criteria_count == expected_criteria
        if criteria_count > expected_criteria:
            raise ValueError(f"criteria receipt has {criteria_count} records; expected at most "
                             f"{expected_criteria}")
        if any(not isinstance(item, dict) or "score" not in item or "evidence" not in item
               for item in criteria.values()):
            raise ValueError("each criterion record must include score and evidence")
        if args.judge_status == "complete" and not criteria_complete:
            raise ValueError(f"a complete judgment requires {expected_criteria} criterion "
                             "records in --criteria-json")
        criteria_path = run / "judgments" / f"{args.arm}-criteria.json"
        criteria_path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(criteria_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(fd, "wb") as stream:
            stream.write(criteria_bytes)
        criteria_hash = digest(criteria_bytes)
    else:
        criteria_path, criteria_hash, criteria_complete, criteria_count = None, None, False, 0
    if args.judge_status == "complete" and not criteria_complete:
        raise ValueError(f"a complete judgment requires {expected_criteria} criterion "
                         "records in --criteria-json")
    if args.judge_status != "complete" and args.rating != "inconclusive":
        raise ValueError("incomplete, timed-out, or failed judgments must use inconclusive rating")
    judged = datetime.now(timezone.utc)
    budget_bytes = run_bytes(run)
    budget_exceeded = budget_bytes > manifest["budget_bytes"]
    eligible = (record["status"] == "complete" and not record["late"]
                and not budget_exceeded and not record["workspace_input_mutations"]
                and args.judge_status == "complete" and judged <= cutoff
                and args.rating != "inconclusive")
    verdict = {"arm": args.arm, "rating": args.rating,
               "eligible_for_comparison": eligible,
               "reason_ineligible": [] if eligible else [
                   reason for reason, condition in (
                       ("incomplete_or_failed", record["status"] != "complete"),
                       ("late_freeze", record["late"]),
                       ("workspace_input_mutation", bool(record["workspace_input_mutations"])),
                       ("incomplete_or_late_judgment",
                        args.judge_status != "complete" or judged > cutoff),
                       ("inconclusive_rating", args.rating == "inconclusive"),
                       ("budget_exceeded", budget_exceeded)) if condition],
               "notes": args.notes, "judge_status": args.judge_status,
               "judge_ack_at": iso(ack), "judge_cutoff_at": iso(cutoff),
               "judged_at": iso(judged), "judge_late": judged > cutoff,
               "criteria_path": str(criteria_path.relative_to(run)) if criteria_path else None,
               "criteria_sha256": criteria_hash, "output_sha256": actual,
               "criteria_count": criteria_count,
               "expected_criteria_count": expected_criteria,
               "criteria_count_source": criteria_count_source,
               "runner_version": 2,
               "case_sha256": manifest["case_sha256"],
               "shared_sha256": manifest["shared_sha256"],
               "method_sha256": arm["method"]["sha256"],
               "workspace_input_sha256": arm["workspace_inputs"],
               "comparison_budget_bytes": budget_bytes,
               "budget_exceeded": budget_exceeded}
    write_json(verdict_path, verdict, exclusive=True)
    if not legacy_manifest:
        arm["verdict"] = str(verdict_path.relative_to(run))
        write_manifest(run, manifest)
    final_budget_bytes = run_bytes(run)
    if final_budget_bytes > manifest["budget_bytes"]:
        for other_arm in manifest["arms"]:
            judgment = run / "judgments" / f"{other_arm}.json"
            if not judgment.exists():
                continue
            prior = read_json(judgment)
            prior["eligible_for_comparison"] = False
            if "budget_exceeded" not in prior["reason_ineligible"]:
                prior["reason_ineligible"].append("budget_exceeded")
            prior["budget_exceeded"] = True
            prior["comparison_budget_bytes"] = final_budget_bytes
            write_json(judgment, prior)
        verdict["eligible_for_comparison"] = False
        if "budget_exceeded" not in verdict["reason_ineligible"]:
            verdict["reason_ineligible"].append("budget_exceeded")
        verdict["budget_exceeded"] = True
        verdict["comparison_budget_bytes"] = final_budget_bytes
        write_json(verdict_path, verdict)
    print(json.dumps(verdict, sort_keys=True))


def session_ref(args):
    path, session_id, spawn = find_session(args.sessions_root,
                                           args.parent_thread_id, args.agent_path)
    record = activity(path, session_id, spawn, args.from_time, args.through)
    print(json.dumps(record, ensure_ascii=False, sort_keys=True))


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prepare", help="freeze packet/method inputs and allocate fresh arms")
    p.add_argument("run_id")
    p.add_argument("--case", required=True)
    p.add_argument("--freeze", required=True)
    p.add_argument("--arm", action="append", type=labelspec, required=True)
    p.add_argument("--criteria-count", type=int, default=5,
                   help="declared quality-rubric criterion count (3-9; default: 5)")
    p.add_argument("--window-seconds", action="append", type=window_spec,
                   help="override an arm's 480-second window as LABEL=SECONDS")
    p.add_argument("--shared-dir", help="public context staged into each workspace as context/")
    p.add_argument("--budget-bytes", type=int, default=DEFAULT_BUDGET)
    p.add_argument("--runs-root", default=str(DEFAULT_RUNS))
    p.set_defaults(func=prepare)
    p = sub.add_parser("start", help="record the actual first acknowledgement")
    p.add_argument("run_id"); p.add_argument("arm"); p.add_argument("--ack-at", required=True)
    p.add_argument("--runs-root", default=str(DEFAULT_RUNS)); p.set_defaults(func=start)
    p = sub.add_parser("freeze", help="snapshot a stopped arm and record observed activity")
    p.add_argument("run_id"); p.add_argument("arm"); p.add_argument("--stopped-at", required=True)
    p.add_argument("--status", choices=("complete", "incomplete", "timeout", "failed", "aborted"), required=True)
    p.add_argument("--reason", default="")
    p.add_argument("--parent-thread-id"); p.add_argument("--agent-path")
    p.add_argument("--sessions-root", default=str(Path.home() / ".codex/sessions"))
    p.add_argument("--runs-root", default=str(DEFAULT_RUNS)); p.set_defaults(func=freeze)
    p = sub.add_parser("abort", help="freeze partial output as aborted")
    p.add_argument("run_id"); p.add_argument("arm"); p.add_argument("--reason", required=True)
    p.add_argument("--stopped-at", default=iso()); p.add_argument("--parent-thread-id")
    p.add_argument("--agent-path"); p.add_argument("--sessions-root", default=str(Path.home() / ".codex/sessions"))
    p.add_argument("--runs-root", default=str(DEFAULT_RUNS)); p.set_defaults(func=lambda a: freeze(a, "aborted"))
    p = sub.add_parser("judge", help="record a rating bound to the frozen output hash")
    p.add_argument("run_id"); p.add_argument("arm"); p.add_argument("--output-sha256", required=True)
    p.add_argument("--judge-ack-at", required=True); p.add_argument("--judge-cutoff-at", required=True)
    p.add_argument("--judge-status", choices=("complete", "incomplete", "timeout", "failed"),
                   default="complete")
    p.add_argument("--criteria-json", help="criterion records; partial JSON is allowed for incomplete judgments")
    p.add_argument("--criteria-count", type=int,
                   help="required for legacy manifests; must match a prepared rubric count")
    p.add_argument("--rating", choices=("pass", "fail", "inconclusive"), required=True)
    p.add_argument("--notes", default="")
    p.add_argument("--runs-root", default=str(DEFAULT_RUNS)); p.set_defaults(func=judge)
    p = sub.add_parser("session-ref", help="find a native child log and extract compact call refs")
    p.add_argument("--parent-thread-id", required=True); p.add_argument("--agent-path", required=True)
    p.add_argument("--from-time", required=True); p.add_argument("--through", required=True)
    p.add_argument("--sessions-root", default=str(Path.home() / ".codex/sessions"))
    p.set_defaults(func=session_ref)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        args.func(args)
    except (OSError, KeyError, ValueError, json.JSONDecodeError) as exc:
        print(f"runner: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
