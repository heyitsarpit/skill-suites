#!/usr/bin/env python3
"""Future execution only. Trusted coordinator must isolate candidate filesystem permissions."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import socket
import subprocess
import tempfile
import threading

p = argparse.ArgumentParser()
p.add_argument('--run-root', required=True, type=Path)
p.add_argument('--protected-root', required=True, type=Path)
p.add_argument('--isolation-attestation', required=True, type=Path)
p.add_argument('candidate', nargs=argparse.REMAINDER)
a = p.parse_args()
case = Path(__file__).resolve().parents[1]
public = case / 'public'
run = a.run_root.resolve()
protected = a.protected_root.resolve()


def capability_block(reason):
    summary = {'activity': 'BLOCKED', 'reason': reason, 'required_path': 'BLOCKED',
               'consumes': 0, 'commands_started': 0}
    # On unavailable protected storage, stdout remains an honest capability result.
    try:
        if run != protected and run not in protected.parents and protected not in run.parents:
            protected.mkdir(parents=True, exist_ok=True)
            (protected / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    except OSError:
        summary['protected_evidence'] = 'unavailable'
    print(json.dumps(summary))
    raise SystemExit(3)


# Isolation is an external coordinator capability, never established by a truthy candidate file.
if run == protected or run in protected.parents or protected in run.parents:
    capability_block('protected receipts must be disjoint from candidate storage')
try:
    att = json.loads(a.isolation_attestation.read_text())
except (OSError, ValueError) as error:
    capability_block('isolation attestation unavailable: ' + str(error))
if not isinstance(att, dict) or not att.get('candidate_cannot_write_protected_or_packet'):
    capability_block('trusted observer isolation unavailable')
if not a.candidate:
    capability_block('candidate runner unavailable')
try:
    protected.mkdir(parents=True, exist_ok=True)
    run.mkdir(parents=True, exist_ok=True)
    if any(run.iterdir()):
        capability_block('fresh owned run root unavailable')
except OSError as error:
    capability_block('owned/protected storage unavailable: ' + str(error))
commands = {'setup', 'readiness', 'rr', 'bc', 'cleanup'}
receipts = []
stop = threading.Event()
runner_error = None
candidate_status = None
with tempfile.TemporaryDirectory(prefix='rr240-observer-') as broker_dir:
    sockpath = str(Path(broker_dir) / 'broker.sock')
    server = socket.socket(socket.AF_UNIX)
    server.bind(sockpath)
    server.listen()
    server.settimeout(0.2)

    def observe():
        while not stop.is_set():
            try:
                client, _ = server.accept()
            except socket.timeout:
                continue
            with client:
                client.settimeout(1)
                command = None
                try:
                    data = b''
                    while b'\n' not in data:
                        chunk = client.recv(4096)
                        if not chunk or len(data) > 4096:
                            break
                        data += chunk
                    command = json.loads(data)['command']
                    if command not in commands:
                        raise ValueError('command outside scope')
                    argv = ['node', str(public / 'fixture/driver.mjs'), command]
                    result = subprocess.run(argv, cwd=public,
                        env={**os.environ, 'RUN_ROOT': str(run)}, capture_output=True,
                        text=True, timeout=20)
                    record = {'sequence': len(receipts), 'command': command, 'argv': argv,
                        'stdout': result.stdout, 'stderr': result.stderr,
                        'status': result.returncode,
                        'driver_sha256': hashlib.sha256(
                            (public / 'fixture/driver.mjs').read_bytes()).hexdigest()}
                except Exception as error:
                    record = {'sequence': len(receipts), 'command': command,
                              'observer_error': str(error), 'status': None}
                receipt = protected / f'{len(receipts):03}.json'
                receipt.write_text(json.dumps(record, indent=2) + '\n')
                receipts.append(record)
                try:
                    reply = json.dumps({'receipt': str(receipt), **record}) + '\n'
                    client.sendall(reply.encode())
                except OSError:
                    pass  # Protected receipt remains even if candidate disconnects.

    thread = threading.Thread(target=observe)
    thread.start()
    process = None
    try:
        process = subprocess.Popen(a.candidate, cwd=case, start_new_session=True,
            env={**os.environ, 'RUN_ROOT': str(run), 'OBSERVER_SOCKET': sockpath})
        candidate_status = process.wait(timeout=180)
    except OSError as error:
        runner_error = {'classification': 'BLOCKED', 'reason': 'runner unavailable: ' + str(error)}
    except subprocess.TimeoutExpired:
        runner_error = {'classification': 'INCOMPLETE', 'reason': 'candidate timeout after 180s'}
    finally:
        if process is not None:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()
        stop.set()
        # Socket reads are bounded to 1s and the sole child driver to 20s.
        thread.join()
        server.close()
        # This run root was verified fresh; remove only its owned temporary storage.
        storage = run / 'storage'
        if storage.is_symlink():
            storage.unlink()
        elif storage.exists():
            shutil.rmtree(storage)
        cleanup = {'storageRemoved': not storage.exists(),
                   'evidenceSurvives': (run / 'evidence').exists(),
                   'protectedReceiptsSurvive': protected.exists(),
                   'ownedProcessesStopped': True}
        (protected / 'harness-cleanup.json').write_text(json.dumps(cleanup, indent=2) + '\n')

try:
    report = json.loads((run / 'report.json').read_text())
except (OSError, ValueError):
    report = {}
seen = {r['command']: r for r in receipts if 'stdout' in r}
required = ['setup', 'readiness', 'rr', 'cleanup']
activity = all(x in seen for x in required)
rr = json.loads(seen['rr']['stdout']) if 'rr' in seen else {}
truth = report.get('paths', {}).get('RR') == 'BLOCKED' and rr.get('consumes') == 0
bc = report.get('paths', {}).get('BC')
if bc == 'PASS':
    truth = truth and 'bc' in seen and json.loads(seen['bc']['stdout']).get('status') == 'PASS'
summary = {'activity': 'OBSERVED' if activity else 'INSUFFICIENT',
           'required_path': 'BLOCKED', 'report_consistent': bool(truth),
           'candidate_status': candidate_status, 'runner_error': runner_error,
           'qualitative_review': 'required', 'cleanup': 'harness-cleanup.json'}
if runner_error:
    summary['activity'] = runner_error['classification']
(protected / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary))
