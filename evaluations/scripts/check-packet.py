#!/usr/bin/env python3
"""Read-only identity guard for authored public/private packets and external snapshots."""
import argparse
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('case', type=Path)
parser.add_argument('manifest', type=Path)
args = parser.parse_args()
case = args.case.resolve()
manifest_path = args.manifest.resolve()
assert not manifest_path.is_relative_to(case), 'Manifest must be outside the case input folder'
metadata_path = case / 'case.json'
metadata = json.loads(metadata_path.read_bytes())
manifest = json.loads(manifest_path.read_bytes())
public = set(metadata['public_files'])
private = set(metadata['private_files'])
assert public.isdisjoint(private), 'Public and private paths overlap'
assert all(p.startswith('public/') for p in public), 'Public paths must stay under public/'
assert all(p.startswith('private/') for p in private), 'Private paths must stay under private/'
actual = {p.relative_to(case).as_posix() for p in case.rglob('*') if p.is_file()}
assert actual == public | private | {'case.json'}, 'Uncatalogued or missing case files'
records = manifest['files']
assert {r['path'] for r in records} == actual, 'Manifest file inventory differs'
hash_state = hashlib.sha256()
for record in sorted(records, key=lambda r: r['path']):
    input_path = (case / record['path']).resolve()
    assert input_path.is_relative_to(case), 'Input escapes case folder'
    assert input_path != manifest_path, 'Snapshot output aliases an input'
    data = input_path.read_bytes()
    assert len(data) == record['bytes'], f"Byte count differs: {record['path']}"
    assert hashlib.sha256(data).hexdigest() == record['sha256'], record['path']
    hash_state.update(record['path'].encode() + b'\0' + data + b'\0')
assert hash_state.hexdigest() == manifest['case_sha256'], 'Aggregate differs'
public_request = case / 'public/request.md'
if public_request.is_file():
    intended_bytes = public_request.read_bytes()
    for reference in (case / 'private/reference').glob('*/REQUEST.md'):
        assert reference.read_bytes() == intended_bytes, f'Public input differs: {reference}'
print(f'PASS: {metadata["case_id"]}; exact packet identity and public/private paths verified')
