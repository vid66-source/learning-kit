"""Offline C# evidence index and interactive map; no compiler/runtime claims."""
import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from datetime import datetime

# `python -I` omits the script directory from sys.path; sibling modules must stay importable.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from project_map_notes import build_reading

SKIP = {'.git', 'Library', 'Temp', 'obj', 'bin', 'node_modules', 'Packages'}
TYPE = re.compile(r'\b(class|interface|struct|enum|record)\s+(\w+)(?:\s*<[^>{}]+>)?\s*(?::\s*([^\{;]+))?\s*\{')
MASK = re.compile(r'//[^\n]*|/\*[\s\S]*?\*/|@"(?:""|[^"])*"|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'')


def masked(source):
    return MASK.sub(lambda m: re.sub(r'[^\n]', ' ', m.group()), source)


def source_revision(root):
    """Read Git labels without changing config; content snapshot remains the authority."""
    def git(*args):
        return subprocess.run(['git', '-C', str(root), *args], check=True,
                              capture_output=True, encoding='utf-8', timeout=10).stdout.strip()
    try:
        commit = git('rev-parse', 'HEAD')
        subject = git('show', '-s', '--format=%s', commit)
        branch = git('rev-parse', '--abbrev-ref', 'HEAD')
        dirty = bool(git('status', '--porcelain', '--untracked-files=normal'))
        return {'commit': commit, 'subject': subject, 'branch': branch, 'dirty': dirty}
    except (OSError, subprocess.SubprocessError, UnicodeError):
        return None


def map_directory_name(project, captured_at, revision, snapshot):
    def slug(value, fallback, limit):
        return re.sub(r'[^a-z0-9]+', '-', value.lower()).strip('-')[:limit].rstrip('-') or fallback
    prefix = slug(project, 'project', 32) + '__' + captured_at[:10]
    if not revision:
        return prefix + '__working__' + snapshot[:8]
    prefix += '__' + revision['commit'][:7]
    if revision['dirty']:
        return prefix + '__working__' + snapshot[:8]
    return prefix + '__' + slug(revision['subject'], 'checkpoint', 80)


def analyze(root):
    root = Path(root).resolve()
    files, nodes, edges, wiring = [], [], [], []
    paths = []
    for directory, folders, filenames in os.walk(root, followlinks=False):
        folders[:] = [name for name in folders if name not in SKIP
                      and not (Path(directory) / name).is_symlink()
                      and root in (Path(directory) / name).resolve().parents]
        paths.extend(Path(directory) / name for name in filenames)
    for path in sorted(paths):
        relative = path.relative_to(root)
        if any(part in SKIP for part in relative.parts) or path.is_symlink() or not path.is_file():
            continue
        if root not in path.resolve().parents:
            continue
        if path.suffix not in {'.cs', '.unity', '.prefab', '.asset', '.meta'}:
            continue
        raw = path.read_bytes()
        source = raw.decode('utf-8-sig', errors='replace')
        item = {'path': relative.as_posix(), 'sha256': hashlib.sha256(raw).hexdigest(),
                'source': source, 'lines': len(source.splitlines())}
        files.append(item)
        if path.suffix != '.cs':
            for match in re.finditer(r'\bguid:\s*([a-fA-F0-9]{32})\b', source):
                wiring.append({'file': item['path'], 'line': source.count('\n', 0, match.start()) + 1,
                               'guid': match[1], 'kind': 'serialized-guid-reference' if path.suffix != '.meta' else 'asset-guid'})
            continue
        code = masked(source)
        for match in TYPE.finditer(code):
            line = code.count('\n', 0, match.start()) + 1
            node = {'id': f"{item['path']}:{line}", 'file': item['path'], 'line': line,
                    'name': match[2], 'kind': match[1], 'bases': (match[3] or '').strip()}
            nodes.append(node)
        for kind, pattern in [
            ('creation-expression', r'\bnew\s+([\w.]+)\s*(?:<[^;{}]+>)?\s*\('),
            ('qualified-call-candidate', r'\b(\w+)\s*\.\s*(\w+)\s*\('),
            ('event-subscription-candidate', r'\b(\w+(?:\.\w+)*)\s*\+='),
            ('declared-type-candidate', r'\b([A-Z]\w*)\s+\w+\s*(?=[;=,)])'),
        ]:
            for match in re.finditer(pattern, code):
                edges.append({'file': item['path'], 'line': code.count('\n', 0, match.start()) + 1,
                              'kind': kind, 'target_name': match[1], 'expression': match[0].strip()})
    for node in nodes:
        for base in node['bases'].split(','):
            if base.strip():
                edges.append({'file': node['file'], 'line': node['line'],
                              'kind': 'base-list-candidate', 'target_name': base.strip(), 'expression': base.strip()})
    for edge in edges:
        candidates = [n['id'] for n in nodes if n['name'] == edge['target_name']]
        edge['targets'] = candidates
        edge['resolution'] = 'name-candidate' if len(candidates) == 1 else 'ambiguous' if candidates else 'unresolved'
    owners = {}
    for wire in wiring:
        if wire['kind'] == 'asset-guid':
            owners.setdefault(wire['guid'], []).append(wire['file'][:-5])
    for wire in wiring:
        wire['asset_candidates'] = owners.get(wire['guid'], [])
    manifest = [(f['path'], f['sha256']) for f in files]
    return {'schema': 1, 'snapshot': hashlib.sha256(json.dumps(manifest).encode()).hexdigest(),
            'files': files, 'nodes': nodes, 'edges': edges, 'wiring': wiring,
            'limits': ['Це пошук кандидатів у тексті коду: без визначення точних символів, вибору перевантажень і компіляції.',
                       'Коментарі та звичайні рядки приховано від пошуку. Необроблені рядки, інтерполяція, гілки препроцесора й складніший синтаксис можуть спричинити пропуски або хибні зв’язки.',
                       'Зазначений тип поля чи параметра не доводить ін’єкцію залежності. Успадкування та реалізацію інтерфейсів потрібно перевірити за змістом коду.',
                       'Посилання GUID не доводять, яка сцена активна, як живе об’єкт, чи викликається подія та в якому порядку виконується код.',
                       'Динамічні зв’язки, рефлексію, зв’язки з пакетами та виключені каталоги не проаналізовано. Файли-символічні посилання пропущено; обирайте звичайний каталог вихідного коду.',
                       'Знімок охоплює лише проіндексовані файли. Він не підтверджує роботу в Play Mode, розуміння матеріалу чи повноту карти всього проєкту.']}


def validate_notes(data, notes):
    if notes.get('snapshot') != data['snapshot']:
        raise ValueError('Semantic notes belong to a different snapshot')
    files = {f['path']: f for f in data['files']}
    for section in ('responsibilities', 'relationships', 'scenarios', 'roadmap'):
        for item in notes.get(section, []):
            # A stale item (from --update) may have lost all evidence; it waits for manual review.
            if not isinstance(item.get('text'), str) or not (item.get('evidence') or item.get('status') == 'stale'):
                raise ValueError('Every semantic item needs text and source evidence')
            item.setdefault('evidence', [])
            if item.get('status') not in {'observed', 'inferred', 'unresolved', 'planned', 'stale'}:
                raise ValueError('Semantic item needs an explicit evidence status')
            for evidence in item['evidence']:
                file = files.get(evidence.get('file'))
                line = evidence.get('line')
                if file is None or type(line) is not int or not 1 <= line <= file['lines']:
                    raise ValueError('Semantic evidence is outside the indexed snapshot')
                if 'start' in evidence or 'end' in evidence:
                    start, end = evidence.get('start'), evidence.get('end')
                    if (type(start) is not int or type(end) is not int
                            or not 0 <= start < end <= len(item['text'])):
                        raise ValueError('Inline evidence range is outside the explanation')
            if 'lesson' in item and not isinstance(item['lesson'], str):
                raise ValueError('Roadmap lesson must be text, for example "04"')
            ranges = sorted(set((e['start'], e['end']) for e in item['evidence'] if 'start' in e))
            if any(right[0] < left[1] for left, right in zip(ranges, ranges[1:])):
                raise ValueError('Inline evidence ranges overlap')
            if 'parts' in item:
                parts = item['parts']
                if not isinstance(parts, list) or any(not isinstance(p, dict)
                        or not isinstance(p.get('text'), str) for p in parts):
                    raise ValueError('Explanation parts need text')
                if ''.join(p['text'] for p in parts) != item['text']:
                    raise ValueError('Explanation parts must preserve the complete text')
                for part in parts:
                    refs = part.get('refs', [])
                    if not isinstance(refs, list) or any(type(i) is not int
                            or not 0 <= i < len(item['evidence']) for i in refs):
                        raise ValueError('Explanation part references missing evidence')
    flow = notes.get('flow')
    if flow is not None:
        nodes = flow.get('nodes', [])
        ids = [node['id'] for node in nodes]
        if len(set(ids)) != len(ids):
            raise ValueError('Flow node IDs must be unique')
        for node in nodes:
            file = files.get(node.get('file'))
            line = node.get('line')
            if file is None or type(line) is not int or not 1 <= line <= file['lines']:
                raise ValueError('Flow source is outside the indexed snapshot')
        for edge in flow.get('edges', []):
            if edge.get('from') not in ids or edge.get('to') not in ids:
                raise ValueError('Flow edge references a missing node')
    return notes


SECTIONS = ('responsibilities', 'relationships', 'scenarios', 'roadmap')


def parse_state(text):
    """Current lesson and gates from a mentor state.md (sections as in the mentor skill)."""
    updated = re.search(r'Last updated:\s*(\d{4}-\d{2}-\d{2})', text)
    section = re.search(r'^## Current lesson and gates\s*$([\s\S]*?)(?=^## |\Z)', text, re.M)
    if not section:
        raise ValueError('state.md has no "## Current lesson and gates" section')
    body = section[1].strip()
    first = body.split('\n\n')[0].replace('\n', ' ')
    lesson = re.split(r'(?<=[.)])\s', first, maxsplit=1)[0].rstrip('.')
    number = re.search(r'\b[Ll]esson\s+(\w+)', lesson)
    gates = []
    bullet = re.search(r'^- Gates[^:\n]*:((?:.*)(?:\n {2,}.*)*)', body, re.M)
    if bullet:
        for chunk in re.split(r'\s*·\s*', ' '.join(bullet[1].split()).rstrip('.')):
            name, _, value = chunk.partition(' — ')
            if name.strip():
                gates.append({'name': name.strip(), 'value': value.strip() or 'unknown'})
    return {'source': 'state.md', 'updated': updated[1] if updated else None, 'lesson': lesson,
            'lesson_number': number[1] if number else None, 'gates': gates}


def update_notes(old_data, old_notes, data):
    """Carry semantic items whose evidence files kept their byte hash; mark the rest stale."""
    old_hash = {f['path']: f['sha256'] for f in old_data['files']}
    new = {f['path']: f for f in data['files']}

    def unchanged(path):
        return path in new and new[path]['sha256'] == old_hash.get(path)

    def in_range(path, line):
        return path in new and type(line) is int and 1 <= line <= new[path]['lines']

    result = {key: copy.deepcopy(value) for key, value in old_notes.items()
              if key not in SECTIONS + ('flow', 'stale_flow', 'snapshot', 'updated_from')}
    result['snapshot'] = data['snapshot']
    result['updated_from'] = {'snapshot': old_data['snapshot'], 'source_revision': old_data.get('source_revision')}
    summary = {'carried': 0, 'stale': 0, 'stale_items': []}
    for section in SECTIONS:
        items = []
        for number, original in enumerate(old_notes.get(section, [])):
            item = copy.deepcopy(original)
            evidence = item.get('evidence', [])
            changed = sorted({e.get('file') for e in evidence if not unchanged(e.get('file'))})
            if not changed and item.get('status') != 'stale':
                summary['carried'] += 1
                items.append(item)
                continue
            summary['stale'] += 1
            summary['stale_items'].append({'section': section, 'index': number, 'files': changed})
            if item.get('status') != 'stale':
                item['previous_status'] = item.get('status')
            item['status'] = 'stale'
            item['stale_files'] = sorted(set(item.get('stale_files', [])) | set(changed))
            kept = [i for i, e in enumerate(evidence) if in_range(e.get('file'), e.get('line'))]
            position = {old: index for index, old in enumerate(kept)}
            item['evidence'] = [evidence[i] for i in kept]
            for part in item.get('parts', []):
                if 'refs' in part:
                    part['refs'] = [position[i] for i in part['refs'] if i in position]
            items.append(item)
        result[section] = items
    flow = old_notes.get('flow')
    if flow is not None:
        flow = copy.deepcopy(flow)
        nodes = flow.get('nodes', [])
        if all(in_range(n.get('file'), n.get('line')) for n in nodes):
            for node in nodes:
                if not unchanged(node.get('file')):
                    node['stale'] = True
            summary['flow'] = 'stale' if any(n.get('stale') for n in nodes) else 'carried'
            result['flow'] = flow
        else:
            # A node points outside the new snapshot: keep the diagram aside for manual repair.
            summary['flow'] = 'moved to stale_flow'
            result['stale_flow'] = flow
    return result, summary


def render(data, notes=None, reading=None, course=None):
    if reading and reading.get('snapshot') != data['snapshot']:
        raise ValueError('Reading companion snapshot mismatch')
    payload = json.dumps({'data': data, 'notes': notes or {}, 'reading': reading or {}, 'course': course or {}},
                         ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    template = Path(__file__).with_name('project_map.html').read_text(encoding='utf-8')
    return template.replace('/*PAYLOAD*/', payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    destination = parser.add_mutually_exclusive_group(required=True)
    destination.add_argument('--out', type=Path, help='Explicit new output directory outside the source root')
    destination.add_argument('--out-parent', type=Path, help='Parent for an automatically named snapshot directory')
    parser.add_argument('--project', help='Project label for snapshot metadata and automatic directory naming')
    semantic = parser.add_mutually_exclusive_group()
    semantic.add_argument('--notes', type=Path, help='Optional snapshot-bound semantic JSON')
    semantic.add_argument('--update', type=Path,
                          help='Previous saved map directory: carry unchanged semantic items, mark the rest stale')
    parser.add_argument('--topics', type=Path, help='Optional conspect topic index for offline reading companions')
    parser.add_argument('--state', type=Path, help='Course state.md: show the current lesson and its gates next to the roadmap')
    parser.add_argument('--docs', type=Path, help='Docs root for --topics; default: docs/ beside the index')
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error('Use an existing source root')
    captured_at = datetime.now().astimezone().isoformat(timespec='seconds')
    revision = source_revision(root)
    data = analyze(root)
    if source_revision(root) != revision:
        parser.error('Git revision/status changed during indexing; retry from a stable source tree')
    saved = args.notes.parent / 'map.json' if args.notes else None
    if saved and saved.is_file():
        # Adding notes to a saved snapshot keeps its original identity; current Git labels are not substituted.
        saved = json.loads(saved.read_text(encoding='utf-8'))
        if saved.get('snapshot') != data['snapshot']:
            parser.error('Saved map.json beside the notes belongs to a different snapshot')
        if args.project and saved.get('project') != args.project:
            parser.error('--project differs from the saved snapshot project')
        for key in ('project', 'captured_at', 'source_revision'):
            if key in saved:
                data[key] = saved[key]
        revision = saved.get('source_revision')
        if args.out_parent and not ('project' in data and 'captured_at' in data):
            parser.error('Saved snapshot lacks project/captured_at; use an explicit --out')
    else:
        if revision:
            data['source_revision'] = revision
        data['project'] = args.project or root.name
        data['captured_at'] = captured_at
    out = (args.out if args.out else args.out_parent / map_directory_name(
        data['project'], data['captured_at'], revision, data['snapshot'])).resolve()
    if out == root or root in out.parents or out.exists():
        parser.error('Use a new output directory outside the source root; saved maps are never overwritten')
    notes = validate_notes(data, json.loads(args.notes.read_text(encoding='utf-8'))) if args.notes else None
    summary = None
    if args.update:
        try:
            old_data = json.loads((args.update / 'map.json').read_text(encoding='utf-8'))
            old_notes = json.loads((args.update / 'semantic.json').read_text(encoding='utf-8'))
        except (OSError, ValueError):
            parser.error('--update needs a saved map directory with map.json and semantic.json')
        if old_notes.get('snapshot') != old_data.get('snapshot'):
            parser.error('--update: semantic.json and map.json of the previous map disagree')
        notes, summary = update_notes(old_data, old_notes, data)
        validate_notes(data, notes)
    course = None
    if args.state:
        try:
            course = parse_state(args.state.read_text(encoding='utf-8'))
        except (OSError, ValueError) as error:
            parser.error(f'--state: {error}')
    out.mkdir(parents=True)
    if course:
        (out / 'course.json').write_text(json.dumps(course, ensure_ascii=False, indent=2), encoding='utf-8')
    (out / 'map.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    if summary:
        (out / 'semantic.json').write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding='utf-8')
    reading = None
    if args.topics:
        reading = build_reading(data, out, args.topics, args.docs)
        (out / 'reading.json').write_text(json.dumps(reading, ensure_ascii=False, indent=2), encoding='utf-8')
    (out / 'index.html').write_text(render(data, notes, reading, course), encoding='utf-8')
    (out / 'map.html').write_text(render(data, notes, reading, course), encoding='utf-8')
    report = {'snapshot': data['snapshot'], 'files': len(data['files']), 'types': len(data['nodes']), 'output': str(out)}
    if summary:
        report['update'] = summary
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
