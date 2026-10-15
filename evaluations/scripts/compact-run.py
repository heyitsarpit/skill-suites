#!/usr/bin/env python3
"""Plan first; compact only the two recognized manual pilots. Never touches Codex logs."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import tarfile

RUNS = ('2026-10-14-route-matching-pilot-001', '2026-10-14-route-matching-pilot-002')
OLD = '/Users/arpit/Developer/workflow/skills/evaluations/runs/'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def packed(value):
    return (json.dumps(value, ensure_ascii=False, separators=(',', ':')) + '\n').encode()

def read(path):
    return json.loads(path.read_text())

def record(path, base):
    data = path.read_bytes()
    return {'path': str(path.relative_to(base)), 'bytes': len(data), 'sha256': digest(data)}

def rewrite(value, root):
    if isinstance(value, str):
        value = value.replace(OLD, str(root) + '/')
        return re.sub(r'([A-Z0-9]+-initial-files\.json|timing-events\.jsonl|cli-[a-z-]+\.txt)(?!\.gz)', r'\1.gz', value)
    if isinstance(value, list):
        return [rewrite(x, root) for x in value]
    if isinstance(value, dict):
        return {k.replace(OLD, str(root) + '/'): rewrite(v, root) for k, v in value.items()}
    return value

def source_ref(session):
    p = Path(session['file'])
    assert p.is_file() and not p.is_symlink(), f'Canonical session absent: {p}'
    assert '/.codex/sessions/' in str(p), f'Unexpected canonical session: {p}'
    first = json.loads(p.open().readline())
    assert first.get('payload', {}).get('id') == session['id'], f'Session ID mismatch: {p}'
    return {'session_id': session['id'], 'path': str(p), 'bytes': p.stat().st_size,
            'sha256': digest(p.read_bytes())}

def flatten_output(value):
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return '\n'.join(x.get('text', '') for x in value if isinstance(x, dict))
    return json.dumps(value)

def call_summary(event, outputs):
    p = event['payload']
    args = p.get('input', p.get('arguments', ''))
    summary = {'timestamp': event.get('timestamp'), 'ordinal': event.get('ordinal'),
               'call_id': p.get('call_id'), 'name': p.get('name'),
               'argument_bytes': len(args.encode()), 'argument_sha256': digest(args.encode())}
    # Retain executed commands through the first heredoc/write payload, never the full Spec body.
    commands = re.findall(r'\bcmd\s*:\s*"((?:\\.|[^"\\])*)"', args)
    if commands:
        summary['commands'] = []
        for command in commands:
            try:
                command = json.loads('"' + command + '"')
            except ValueError:
                pass
            head = command.split("<<", 1)[0]
            if head != command:
                head += '<< [artifact body omitted; see argument hash and canonical call]'
            summary['commands'].append(head)
    summary['read_targets'] = sorted(set(re.findall(
        r'(?:\.agents/skills/|snapshot/|\.\./)[^\s\"\x27;\\,)]+', args)))
    summary['artifact_targets'] = sorted(set(re.findall(
        r'[^\s\"\x27;\\,)]+\.(?:spec|index|json|md)(?=[\s\"\x27;\\,)]|$)', args)))
    # Preserve every diagnostic line, exit code, and wall-time line. Repeated artifacts stay by hash.
    observations = []
    for output in outputs.get(p.get('call_id'), []):
        text = flatten_output(output['payload'].get('output', ''))
        observations.append({'timestamp': output.get('timestamp'), 'ordinal': output.get('ordinal'),
                             'bytes': len(text.encode()), 'sha256': digest(text.encode()),
                             'diagnostics': [line for line in text.splitlines() if re.search(
                                 r'(?i)(^Wall time|^Process exited|exit_code|^Exit code|^Traceback|'
                                 r'^cat:|^.*Error:|^Repository check found|^.*:[0-9]+: |'
                                 r'^.*(?:No such file or directory|Permission denied)|'
                                 r'^Error|^Warning|^error:|^warning:)', line)]})
    summary['results'] = observations
    return summary

def prepare(root):
    writes, removes, plans = {}, {}, []
    bundle_maps = {}
    for name in RUNS:
        run = root / name
        assert run.is_dir() and not run.is_symlink(), f'Unrecognized run: {run}'
        manifest_identity = read(run / 'manifest.json')
        assert manifest_identity.get('run_id') == name
        assert manifest_identity.get('status') == 'complete_with_limitations'
        files = sorted(p for p in run.rglob('*') if p.is_file())
        assert not any(p.is_symlink() for p in run.rglob('*')), 'Symlink in run'
        if (run / 'retention.json').exists():
            plans.append({'run_id': name, 'status': 'already_compact'})
            continue
        sessions = read(run / 'author-sessions.json')
        refs = {label: source_ref(session) for label, session in sessions.items()}
        protected = [record(p, run) for p in files if p.parts[len(run.parts)] in
                     ('outputs', 'late-outputs', 'judgments') or
                     p.is_relative_to(run / 'snapshot' / 'case')]
        for key, expected in read(run / 'manifest.json').get('snapshot_hashes', {}).items():
            relative = key if key.startswith('snapshot/') else 'snapshot/' + key
            original = run / relative
            if original.is_file():
                assert digest(original.read_bytes()) == expected, original
        # Verify all recorded frozen files before planning any deletion.
        freeze = read(run / 'freeze.json')
        candidates = freeze.get('candidates', [])
        if isinstance(candidates, dict):
            candidates = candidates.values()
        for candidate in candidates:
            for path, expected in candidate.get('files', {}).items():
                if isinstance(expected, dict):
                    expected = expected['sha256']
                actual = run / 'outputs' / candidate['label'] / path
                assert actual.is_file() and digest(actual.read_bytes()) == expected, actual
        methods = {str(p.relative_to(run / 'snapshot' / 'methods')): p.read_bytes()
                   for p in (run / 'snapshot' / 'methods').rglob('*') if p.is_file()}
        method_hashes = {key: digest(data) for key, data in sorted(methods.items())}
        bundle_id = digest(packed(method_hashes))
        bundle = root / '_inputs' / (bundle_id + '.tar.gz')
        if bundle_id not in bundle_maps:
            buffer = io.BytesIO()
            with tarfile.open(fileobj=buffer, mode='w') as archive:
                for key, data in sorted(methods.items()):
                    info = tarfile.TarInfo(key)
                    info.size, info.mtime, info.mode = len(data), 0, 0o644
                    archive.addfile(info, io.BytesIO(data))
            compressed = gzip.compress(buffer.getvalue(), mtime=0)
            with tarfile.open(fileobj=io.BytesIO(compressed), mode='r:gz') as archive:
                assert {m.name: digest(archive.extractfile(m).read()) for m in archive.getmembers()} == method_hashes
            if bundle.exists():
                assert bundle.read_bytes() == compressed, 'Existing input bundle differs'
            else:
                writes[bundle] = compressed
            bundle_maps[bundle_id] = method_hashes
        writes[root / '_inputs' / (bundle_id + '.json')] = packed({'members': method_hashes})
        writes[run / 'input-bundle.json'] = packed({'bundle': '../' + str(bundle.relative_to(root)),
            'sha256': digest(writes.get(bundle, bundle.read_bytes() if bundle.exists() else b'')),
            'restore': 'Extract archive members beneath snapshot/methods in a separate temporary directory.',
            'member_manifest': '../_inputs/' + bundle_id + '.json'})
        ledger = {'version': 1, 'sources': refs, 'limits':
            'Only recorded author sessions/calls are selected. Calls do not prove attention or application.',
            'candidates': {}}
        for label in sessions:
            receipts = run / 'receipts' / label
            copied = sorted(receipts.glob('session*.jsonl'))
            native_events = {e['ordinal']: e for e in map(json.loads,
                Path(sessions[label]['file']).read_text().splitlines())}
            events = {}
            copied_refs = []
            for path in copied:
                selected = list(map(json.loads, path.read_text().splitlines()))
                assert all(native_events.get(e['ordinal']) == e for e in selected), path
                copied_refs.append({**record(path, run), 'events': len(selected),
                    'first_ordinal': selected[0]['ordinal'], 'last_ordinal': selected[-1]['ordinal'],
                    'first_timestamp': selected[0]['timestamp'], 'last_timestamp': selected[-1]['timestamp'],
                    'verified': 'Every selected event equals its canonical ordinal; not a raw byte prefix.'})
                for ordinal, event in enumerate(selected, 1):
                    payload = event.get('payload', {})
                    if payload.get('type') in ('custom_tool_call', 'function_call',
                            'custom_tool_call_output', 'function_call_output', 'turn_aborted'):
                        event.setdefault('ordinal', ordinal)
                        key = (payload.get('call_id'), payload.get('type'), event.get('timestamp'))
                        events[key] = event
            outputs = {}
            calls, terminal = [], []
            for event in events.values():
                p = event['payload']
                if p.get('type') in ('custom_tool_call_output', 'function_call_output'):
                    outputs.setdefault(p.get('call_id'), []).append(event)
                elif p.get('type') in ('custom_tool_call', 'function_call'):
                    calls.append(event)
                else:
                    terminal.append(event)
            ledger['candidates'][label] = {'frozen_artifacts': [x for x in protected
                if x['path'].startswith('outputs/' + label + '/')], 'calls': [call_summary(e, outputs) for e in
                sorted(calls, key=lambda x: x.get('timestamp', ''))], 'terminal': terminal,
                'copied_sources': copied_refs}
        writes[run / 'activity-ledger.json.gz'] = gzip.compress(packed(ledger), mtime=0)
        progression = []
        for p in files:
            if p.is_relative_to(run / 'progression'):
                progression.append({**record(p, run), 'mtime_ns': p.stat().st_mtime_ns,
                    'lines': len(p.read_bytes().splitlines()),
                    'content_source': 'canonical author call; latest bytes in frozen/late output when equal'})
        writes[run / 'progression-inventory.json.gz'] = gzip.compress(packed({'files': progression,
            'limits': 'Checkpoint paths, hashes and sizes retained; intermediate byte copies removed.'}), mtime=0)
        # Reduce embedded write arguments without changing clocks, submitted hashes or diagnostics.
        for name2 in ('method-lane.json', 'controller-lock.json'):
            p = run / name2
            if not p.exists():
                continue
            value = read(p)
            if name2 == 'method-lane.json':
                for label, candidate in value.get('candidates', {}).items():
                    if 'finalization_calls' in candidate:
                        candidate['finalization_calls'] = [
                            {'timestamp': x.get('timestamp'), 'argument_sha256': digest(x['input'].encode()),
                             'source': 'activity-ledger.json.gz', 'argument_bytes': len(x['input'].encode())}
                            for x in candidate['finalization_calls']]
            else:
                judge_clock = read(run / 'judge-clock-receipt.json')
                judge_ref = source_ref({'file': judge_clock['source_file'], 'id': judge_clock['session_id']})
                value['canonical_source'] = judge_ref
                value['write_calls'] = [call_summary(e, {}) for e in value.get('write_calls', [])]
                value['clock_precision'] = 'whole seconds; file mtimes record write completion'
            writes[p] = packed(rewrite(value, root))
        remove = []
        for p in files:
            rel = str(p.relative_to(run))
            if (p.is_relative_to(run / 'snapshot' / 'methods') or
                p.is_relative_to(run / 'progression') or
                (rel.startswith('receipts/') and (p.name.startswith('session') or
                    p.name.startswith('actual-call')))):
                remove.append(p)
        for p in files:
            if (p.name.endswith('-initial-files.json') or p.name == 'timing-events.jsonl' or
                    (p.name.startswith('cli-') and p.suffix == '.txt')):
                writes[p.with_name(p.name + '.gz')] = gzip.compress(p.read_bytes(), mtime=0)
                remove.append(p)
        # Storage references are mutable; semantic observations and ratings are not.
        for p in files:
            if p.suffix == '.json' and p not in remove and p not in writes and 'judgments' not in p.parts:
                value = read(p)
                updated = rewrite(value, root)
                if p.name == 'final-record-hashes.json':
                    updated['_retention_note'] = 'Historical pre-compaction captures; hashes are not current storage hashes.'
                if value != updated:
                    writes[p] = packed(updated)
        manifest = rewrite(read(run / 'manifest.json'), root)
        manifest.pop('method_hashes', None)
        manifest['method_hash_manifest'] = 'input-bundle.json'
        if 'snapshot_hashes' in manifest:
            manifest['snapshot_hashes'] = {k: v for k, v in manifest['snapshot_hashes'].items()
                if not k.startswith(('methods/', 'snapshot/methods/'))}
        observation = run / 'initial-outside-read-observation.json'
        if observation.exists():
            writes[observation] = packed([{'label': e['label'], 'call': call_summary(e['call'],
                {e['call']['payload']['call_id']: [e['output']]}),
                'source': refs[e['label']]} for e in read(observation)])
        manifest['retention'] = {'policy': 'compact-v1', 'activity': 'activity-ledger.json.gz',
            'progression': 'progression-inventory.json.gz', 'method_inputs': 'input-bundle.json',
            'raw_sessions': 'canonical Codex paths only; no local transcript copies'}
        writes[run / 'manifest.json'] = packed(manifest)
        report = (run / 'report.md').read_text()
        report += '\n## Record retention\n\n'
        report += ('Semantic evidence is unchanged. Frozen outputs, judgments, case snapshots and diagnostics\n'
                   'remain. [Observed activity](activity-ledger.json.gz) records canonical session IDs, hashes,\n'
                   'actual calls and diagnostic lines. Raw session copies are no longer stored here.\n'
                   '[Checkpoint inventory](progression-inventory.json.gz) retains paths, timestamps, hashes and\n'
                   'sizes. [Method inputs](input-bundle.json) reference one shared, lossless gzip archive.\n'
                   'Read `.json.gz` evidence with a gzip reader; compression preserves every JSON field.\n')
        writes[run / 'report.md'] = report.encode()
        before = sum(p.stat().st_size for p in files)
        after = before - sum(p.stat().st_size for p in remove)
        after += sum(len(data) - (p.stat().st_size if p.exists() else 0)
                     for p, data in writes.items() if p.is_relative_to(run))
        plan = {'run_id': run.name, 'before_bytes': before, 'after_bytes_before_retention_record': after,
                'removed_files': [record(p, run) for p in remove], 'protected': protected,
                'canonical_sources': refs, 'method_bundle': str(bundle.relative_to(root)),
                'budget_bytes': 250000, 'budget_exceeded': after > 250000,
                'retained': 'Frozen/late outputs, immutable quality, case/review, structural checks, clocks, failures',
                'extracted': 'Actual calls/results diagnostics, canonical sources, checkpoint hashes/times',
                'removed': 'Copied raw sessions/call payloads, checkpoint contents, duplicate method inputs'}
        writes[run / 'retention-evidence.json.gz'] = gzip.compress(packed(plan), mtime=0)
        writes[run / 'retention.json'] = packed({k: v for k, v in plan.items()
            if k not in ('removed_files', 'protected', 'canonical_sources')})
        for _ in range(4):
            plan['after_bytes'] = after + len(writes[run / 'retention-evidence.json.gz']) + len(writes[run / 'retention.json'])
            plan['budget_exceeded'] = plan['after_bytes'] > plan['budget_bytes']
            writes[run / 'retention-evidence.json.gz'] = gzip.compress(packed(plan), mtime=0)
            writes[run / 'retention.json'] = packed({k: v for k, v in plan.items()
                if k not in ('removed_files', 'protected', 'canonical_sources')})
        plans.append(plan)
        removes.update({p: digest(p.read_bytes()) for p in remove})
    return writes, removes, plans

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    root = args.root.absolute()
    assert root.name == 'evaluation-runs' and root.is_dir() and not root.is_symlink()
    assert root.resolve() == root, 'Root must be canonical, without symlinks'
    assert not any(p.is_symlink() for p in root.rglob('*')), 'Symlink in storage root'
    writes, removes, plans = prepare(root)
    if not writes and not removes:
        print(json.dumps({'mode': 'already_compact', 'runs': plans}, indent=2))
        return
    summary = {'mode': 'apply' if args.apply else 'dry-run', 'runs': plans,
               'write_bytes': sum(len(x) for x in writes.values()), 'remove_bytes': sum(p.stat().st_size for p in removes),
               'remove_files': len(removes), 'write_files': len(writes)}
    all_files = [p for p in root.rglob('*') if p.is_file() and p.name != 'COMPACTION-PLAN.json']
    summary['before_total_bytes'] = sum(p.stat().st_size for p in all_files)
    summary['after_total_without_plan_bytes'] = summary['before_total_bytes'] - summary['remove_bytes'] + sum(
        len(data) - (p.stat().st_size if p.exists() else 0) for p, data in writes.items())
    summary['after_total_bytes'] = summary['after_total_without_plan_bytes']
    for _ in range(3):
        summary['after_total_bytes'] = summary['after_total_without_plan_bytes'] + len(packed(summary))
    # PLAN is reviewable evidence, not a recovery copy of removed contents.
    (root / 'COMPACTION-PLAN.json').write_bytes(packed(summary))
    if args.apply:
        for p, data in writes.items():
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        for plan in plans:
            if plan.get('status') == 'already_compact':
                continue
            run = root / plan['run_id']
            for item in plan['protected']:
                assert digest((run / item['path']).read_bytes()) == item['sha256']
            for source in plan['canonical_sources'].values():
                assert Path(source['path']).is_file()
        for p, expected in removes.items():
            assert digest(p.read_bytes()) == expected, f'Changed during planning: {p}'
            p.unlink()
        for name in RUNS:
            for p in sorted((root / name).rglob('*'), key=lambda p: len(p.parts), reverse=True):
                if p.is_dir() and not any(p.iterdir()):
                    p.rmdir()
    print(json.dumps({k: v for k, v in summary.items() if k != 'runs'}, indent=2))
    for plan in plans:
        print(json.dumps({k: v for k, v in plan.items() if k in ('run_id', 'status', 'before_bytes',
            'after_bytes', 'budget_exceeded')}, indent=2))

if __name__ == '__main__':
    main()
