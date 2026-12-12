#!/usr/bin/env python3
"""Update bilingual Cartoon Logs navigation without rewriting article content."""
from pathlib import Path
import re
import sys
from datetime import date

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
BASE = ROOT / 'cartoon-log'
START = '<!-- cartoon-navigation:start -->'
END = '<!-- cartoon-navigation:end -->'
BLOCK = re.compile(r'(?ms)^' + re.escape(START) + r'\n.*?^' + re.escape(END) + r'\n?')
SWITCH = re.compile(r'(?m)^<div class="language-switch">[^\n]*</div>[ \t]*$')
LEGACY = re.compile(r'(?ms)^:::[ \t]+\{\.cartoon-nav\}[ \t]*\n(.*?)^:::[ \t]*$')
DATE = re.compile(r'\d{4}-\d{2}-\d{2}')


def nav(prev, nxt, ko):
    filename = 'index-ko.qmd' if ko else 'index.qmd'
    listing = '../../cartoon-log-ko.qmd' if ko else '../../cartoon-log.qmd'
    labels = ('‹ 이전 카툰', '목록으로', '다음 카툰 ›') if ko else ('‹ Previous cartoon', 'Back to list', 'Next cartoon ›')
    def link(label, target):
        if target is None:
            return f'<span class="btn btn-outline-secondary btn-sm disabled" aria-disabled="true">{label}</span>'
        return f'[{label}]({target}){{.btn .btn-outline-secondary .btn-sm}}'
    targets = (f'../{prev.name}/{filename}' if prev else None, listing, f'../{nxt.name}/{filename}' if nxt else None)
    return '\n'.join([START, '', '::: {.cartoon-nav .d-flex .flex-wrap .justify-content-between .align-items-center .gap-2 .my-3}', '', '\n\n'.join(link(label, target) for label, target in zip(labels, targets)), '', ':::', '', END])


def main():
    if not BASE.is_dir() or not all((ROOT / p).is_file() for p in ['cartoon-log.qmd', 'cartoon-log-ko.qmd']):
        sys.exit('ERROR: Run from the Zi-SEM repository root, or pass its path.')
    folders = []
    for p in sorted(BASE.iterdir()):
        if not p.is_dir() or not DATE.fullmatch(p.name):
            continue
        date.fromisoformat(p.name)
        if not all((p / f).is_file() for f in ['index.qmd', 'index-ko.qmd']):
            sys.exit(f'ERROR: Missing language version in {p}. No files changed.')
        folders.append(p)
    if not folders:
        sys.exit('ERROR: No cartoon entries found.')
    changes = []
    for i, folder in enumerate(folders):
        prev = folders[i-1] if i else None
        nxt = folders[i+1] if i+1 < len(folders) else None
        for ko, fn in [(False, 'index.qmd'), (True, 'index-ko.qmd')]:
            p = folder / fn
            raw = p.read_bytes()
            text = raw.decode('utf-8-sig').replace('\r\n', '\n')
            if text.count(START) != text.count(END):
                sys.exit(f'ERROR: Unbalanced navigation markers in {p}. No files changed.')
            clean = BLOCK.sub('', text)
            if START in clean or END in clean:
                sys.exit(f'ERROR: Invalid navigation markers in {p}. No files changed.')
            for old in LEGACY.finditer(clean):
                lines = [line.strip() for line in old.group(1).splitlines() if line.strip()]
                if not lines or not all(re.fullmatch(r'\[[^\]]+\]\(\.\./[^)]+\.qmd\)', line) for line in lines):
                    sys.exit(f'ERROR: Unexpected legacy navigation in {p}. No files changed.')
            clean = LEGACY.sub('', clean)
            if re.search(r'(?i)\b(?:cartoon-nav|previous cartoon|next cartoon|back to list|이전 카툰|다음 카툰|목록으로)\b', clean):
                # Avoid silently duplicating hand-written navigation, if any.
                sys.exit(f'ERROR: Existing unmarked navigation in {p}. No files changed.')
            matches = list(SWITCH.finditer(clean))
            if len(matches) != 1:
                sys.exit(f'ERROR: Expected one language switch in {p}. No files changed.')
            end = matches[0].end()
            block = nav(prev, nxt, ko)
            updated = clean[:end] + '\n\n' + block + '\n\n' + clean[end:].lstrip('\n').rstrip() + '\n\n' + block + '\n'
            # Removing old blocks can leave extra terminal blank lines; rstrip above makes reruns stable.
            if updated != text:
                out = updated.replace('\n', '\r\n') if b'\r\n' in raw else updated
                data = out.encode('utf-8')
                if raw.startswith(b'\xef\xbb\xbf'):
                    data = b'\xef\xbb\xbf' + data
                changes.append((p, data))
    for p, data in changes:
        p.write_bytes(data)
        print('Updated:', p.relative_to(ROOT))
    print(f'Cartoons: {len(folders)}; pages checked: {2*len(folders)}; pages updated: {len(changes)}')

if __name__ == '__main__':
    main()
