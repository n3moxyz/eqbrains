#!/usr/bin/env python3
from __future__ import annotations
import re, sys
from pathlib import Path
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
skip = {'.git','node_modules','.venv','venv','__pycache__'}
patterns = {
  'possible secret assignment': re.compile(r'(?i)(api[_-]?key|secret|token|password|cookie|authorization)\s*[:=]\s*[A-Za-z0-9_./+\-]{12,}'),
  'private absolute path': re.compile(r'/Users/[^\s`]+|/home/[^\s`]+'),
  'telegram/chat id-like number': re.compile(r'(?<!\d)-100\d{8,}|(?<!\d)\d{8,12}(?!\d)'),
  'email address': re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'),
}
failed = False
for p in root.rglob('*'):
    if any(part in skip for part in p.parts) or not p.is_file() or p.name in {'LICENSE', 'validate_public_safe.py'}:
        continue
    try:
        text = p.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        continue
    for label, rx in patterns.items():
        for m in rx.finditer(text):
            snippet = text[max(0,m.start()-50):m.end()+50]
            if any(x in snippet for x in ['{{', '}}', 'example.com', 'FAKE_', 'REDACTED']):
                continue
            print(f'{p}:{text[:m.start()].count(chr(10))+1}: {label}: {m.group(0)[:100]}')
            failed = True
if failed:
    raise SystemExit(1)
print('public-safety scan passed')
