"""Run from repo root after staging: python3 scripts/check_docs.py plan|finish TARGET."""
import argparse
import re
import subprocess
from pathlib import Path

FOLDERS = ('docs/Entwicklungsplan', 'docs/Langzeitroadmap', 'docs/Changelog')


def git(*args):
    return subprocess.check_output(['git', *args])


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def tree(ref):
    result = {}
    for entry in git('ls-tree', '-r', '-z', ref, '--', *FOLDERS).split(b'\0'):
        if entry:
            meta, name = entry.split(b'\t', 1)
            result[name.decode()] = meta
    return result


def check(phase, target):
    base = git('rev-parse', '--verify', target + '^{commit}').decode().strip()
    git('merge-base', '--is-ancestor', base, 'HEAD')
    staged = git('write-tree').decode().strip()
    old, new = tree(base), tree(staged)
    changes = git('diff', '--name-only', '--no-renames', '-z', base, staged).decode().split('\0')
    if phase == 'plan':
        allowed = {'CHANGELOG.md', 'ROADMAP.md', 'docs/CHANGELOG_APP.md',
                   'docs/ROADMAP.md', 'docs/CHANGELOG.md'}
        for name in filter(None, changes):
            require(name in allowed or name.startswith(tuple(d + '/' for d in FOLDERS)),
                    'Plan enthält fachfremde Änderung: ' + name)
    for name in old:
        if not name.endswith('/aktuell.md'):
            require(old[name] == new.get(name), 'Archiv geändert: ' + name)
    number = 1 + sum(bool(re.fullmatch(FOLDERS[0] + r'/[0-9]{4,}\.md', n)) for n in old)
    require((number % 2 == 1) == (phase == 'plan'), 'Falsche Phase im Zielbranch')
    for folder in FOLDERS:
        current = folder + '/aktuell.md'
        latest = folder + f'/{number:04}.md'
        expected = {folder + f'/{i:04}.md' for i in range(1, number + 1)}
        expected.add(current)
        history = folder + '/Vorgeschichte.md'
        if history in old or (number == 1 and history in new):
            expected.add(history)
        require({n for n in new if n.startswith(folder + '/')} == expected,
                'Fehlende oder unerwartete Fassung in ' + folder)
        require(new[current] == new[latest] and new[current].startswith(b'100644 blob '),
                'Aktuelle Fassung weicht ab oder ist keine normale Datei: ' + current)
        require(new[current] != old.get(current), 'Unveränderte Fassung: ' + current)
        data = git('show', staged + ':' + current)
        require(data.strip(), 'Leeres Dokument: ' + current)
        for name in (latest, current):
            path = Path(name)
            require(not path.is_symlink() and path.is_file() and path.read_bytes() == data,
                    'Arbeitskopie weicht vom Index ab: ' + name)
    plan = FOLDERS[0] + '/aktuell.md'
    content = git('show', staged + ':' + plan).decode()
    require(re.search(r'^Freigabe: Nutzer · [0-9]{4}-[0-9]{2}-[0-9]{2} · Plan [0-9]+\b', content, re.M),
            'Freigabevermerk fehlt')
    if phase == 'finish':
        approved = git('show', base + ':' + plan).decode().rstrip()
        require(content.startswith(approved + '\n') and '## Ergebnis' in content[len(approved):],
                'Genehmigten Plan unverändert lassen und Ergebnis ergänzen')
    print(f'{phase} · {number:04} · Dokumentprüfung bestanden')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=['plan', 'finish'])
    parser.add_argument('target', help='Aktualisierter Zielbranch, z.B. origin/main')
    args = parser.parse_args()
    check(args.phase, args.target)
