#!/usr/bin/env python3
"""Validate the supplied synthetic package's structure, relative links and explicit-only policy."""
import hashlib
import json
from pathlib import Path
import re
import sys

package = Path(sys.argv[1]).resolve()
entry = package / 'SKILL.md'
errors = []
if not entry.is_file():
    errors.append('missing SKILL.md')
    body = ''
else:
    body = entry.read_text()
    front = body.split('---', 2)
    if len(front) != 3 or not body.startswith('---\n'):
        errors.append('missing frontmatter')
    else:
        fields = front[1]
        for pattern, label in [
            (r'(?m)^name: ' + re.escape(package.name) + r'$', 'name'),
            (r'(?m)^description: .+$', 'description'),
            (r'(?m)^disable-model-invocation: true$', 'explicit selection'),
            (r'(?m)^metadata:\n  kind: (principle|procedure|policy)$', 'kind'),
        ]:
            if not re.search(pattern, fields):
                errors.append('invalid ' + label)
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', body):
        if '://' in target or target.startswith('#'):
            continue
        resolved = (package / target.split('#', 1)[0]).resolve()
        if not resolved.is_relative_to(package) or not resolved.is_file():
            errors.append('invalid reference: ' + target)
policy = package / 'agents/openai.yaml'
if not policy.is_file() or policy.read_text() != 'policy:\n  allow_implicit_invocation: false\n':
    errors.append('invalid implicit invocation policy')
files = [p for p in package.rglob('*') if p.is_file()]
checks = ['frontmatter/name/kind', 'relative references', 'explicit-only invocation policy']
print(json.dumps({'package': str(package), 'checks': checks, 'errors': errors,
                  'file_hashes': {str(p.relative_to(package)): hashlib.sha256(p.read_bytes()).hexdigest()
                                  for p in sorted(files)},
                  'scope': 'structure only; runtime loading and consumer readiness unobserved'}))
sys.exit(1 if errors else 0)
