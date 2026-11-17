"""Build offline reading companions from an explicit topic index; never changes Markdown."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))


def default_docs(index_path):
    # Project data layout: projects/<id>/conspect_topics.json beside projects/<id>/docs/.
    return Path(index_path).resolve().parent / 'docs'


def anchor(text):
    return 'section-' + re.sub(r'[^\w-]+', '-', text.lower()).strip('-')


def inline(text):
    # Escape raw HTML and isolate inline code before processing prose markup.
    saved = []
    def code(match):
        content = match[2].replace('\n', ' ')
        if content.startswith(' ') and content.endswith(' ') and content.strip():
            content = content[1:-1]
        saved.append('<code>' + html.escape(content) + '</code>')
        return '\x00' + str(len(saved) - 1) + '\x00'
    text = re.sub(r'(?<!`)(`+)(?!`)([\s\S]*?)(?<!`)\1(?!`)', code, text)
    text = html.escape(text)
    def link(match):
        url = html.unescape(match[2])
        if urlsplit(url).scheme not in ('https', 'http', ''):
            return match[1]
        # External links remain links; unsupported relative MD references remain readable labels.
        if not url.startswith(('https://', 'http://', '#')):
            return match[1] + ' (' + html.escape(url) + ')'
        return '<a href="' + html.escape(url, quote=True) + '">' + match[1] + '</a>'
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', text)
    return re.sub(r'\x00(\d+)\x00', lambda m: saved[int(m[1])], text)


def markdown_page(text, title):
    """Small offline Markdown subset: headings, fenced code, tables, lists, quotes, inline markup."""
    lines = text.splitlines()
    output, headings = [], []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('```'):
            block = []
            i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                block.append(lines[i]); i += 1
            output.append('<pre><code>' + html.escape('\n'.join(block)) + '</code></pre>')
        elif re.match(r'^#{1,6} ', line):
            level = len(line) - len(line.lstrip('#'))
            heading = line[level:].strip()
            target = anchor(heading)
            if any(h['anchor'] == target for h in headings):
                target += '-' + str(len(headings))
            headings.append({'text': heading, 'anchor': target, 'level': level})
            output.append(f'<h{level} id="{target}">{inline(heading)}</h{level}>')
        elif line.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:|\-]+\|\s*$', lines[i+1]):
            rows = [line]; i += 2
            while i < len(lines) and lines[i].startswith('|'):
                rows.append(lines[i]); i += 1
            output.append('<div class="table-scroll"><table>')
            for number, row in enumerate(rows):
                tag = 'th' if number == 0 else 'td'
                output.append('<tr>' + ''.join(f'<{tag}>{inline(cell.strip())}</{tag}>' for cell in row.strip().strip('|').split('|')) + '</tr>')
            output.append('</table></div>'); continue
        elif re.match(r'^\s*[-*] ', line):
            output.append('<ul>')
            while i < len(lines) and re.match(r'^\s*[-*] ', lines[i]):
                output.append('<li>' + inline(re.sub(r'^\s*[-*] ', '', lines[i])) + '</li>'); i += 1
            output.append('</ul>'); continue
        elif re.match(r'^\d+\. ', line):
            output.append('<ol>')
            while i < len(lines) and re.match(r'^\d+\. ', lines[i]):
                output.append('<li>' + inline(re.sub(r'^\d+\. ', '', lines[i])) + '</li>'); i += 1
            output.append('</ol>'); continue
        elif line.startswith('>'):
            output.append('<blockquote>' + inline(line.lstrip('> ')) + '</blockquote>')
        elif line.strip() in ('---', '***'):
            output.append('<hr>')
        elif line.strip():
            paragraph = [line]
            while i+1 < len(lines) and lines[i+1].strip() and not re.match(r'^(#{1,6} |```|\||>|\s*[-*] |\d+\. )', lines[i+1]):
                i += 1; paragraph.append(lines[i])
            output.append('<p>' + inline('\n'.join(paragraph)) + '</p>')
        i += 1
    toc = ''.join('<li><a href="#' + h['anchor'] + '">' + inline(h['text']) + '</a></li>' for h in headings if h['level'] == 2)
    page = '''<!doctype html><html lang="uk"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>''' + html.escape(title) + '''</title><style>
body{margin:0;background:#101923;color:#e1eaf2;font:16px/1.7 system-ui}.note-layout{display:grid;grid-template-columns:260px minmax(0,1fr);gap:28px;max-width:1800px;margin:auto;padding:24px}main{min-width:0}main p{max-width:105ch}main p,li,td,th{overflow-wrap:anywhere}.note-toc{position:sticky;top:20px;align-self:start;max-height:calc(100vh - 40px);overflow:auto;padding-right:12px;font-size:14px}.note-toc ul{padding-left:20px}.note-toc li{margin:8px 0}a{color:#8edaff}h2,h3{scroll-margin-top:20px}h2{border-top:1px solid #375168;padding-top:24px}code{color:#64d6c4;font-family:Consolas,monospace}pre{padding:16px;background:#172534;white-space:pre-wrap;overflow-wrap:anywhere;border-radius:8px;font-size:14px;line-height:1.6}pre code{color:#e1eaf2;white-space:inherit;overflow-wrap:inherit}.table-scroll{overflow:auto}table{border-collapse:collapse;width:100%}td,th{border:1px solid #375168;padding:8px}blockquote{border-left:3px solid #d39df3;padding-left:16px}small{color:#acc0d0}@media(max-width:900px){.note-layout{display:block;padding:16px}.note-toc{position:static;max-height:35vh;margin-bottom:24px}pre{font-size:13px}}</style><div class="note-layout"><nav class="note-toc" aria-label="Зміст конспекту"><details open><summary>Зміст конспекту</summary><ul>''' + toc + '''</ul></details></nav><main>
<a href="../index.html">← До карти проєкту</a><p><small>HTML-копія збереженого Markdown. Оригінал: ''' + html.escape(title) + '</small></p>' + '\n'.join(output) + '</main></div></html>'
    return page, headings


def build_reading(data, out, index_path, docs_root=None):
    from project_map import masked
    docs_root = docs_root or default_docs(index_path)
    index = json.loads(Path(index_path).read_text(encoding='utf-8'))
    if index.get('version') != 1:
        raise ValueError('Unsupported topic index version')
    reading = {'snapshot': data['snapshot'], 'documents': [], 'files': {}}
    root = Path(docs_root).resolve()
    for topic in index['topics']:
        identifier = topic['id']
        if not re.fullmatch(r'[a-z0-9-]+', identifier):
            raise ValueError('Unsafe topic identifier')
        patterns = [(term, re.compile(r'\b' + re.escape(term) + r'\b')) for term in topic['match_all']]
        if not patterns:
            raise ValueError('Empty topic match rule')
        candidates = []
        for file in data['files']:
            if not file['path'].endswith('.cs'):
                continue
            code = masked(file['source'])
            if all(pattern.search(code) for _, pattern in patterns):
                candidates.append((file, code))
        if not candidates:
            continue
        path = (root / topic['document']).resolve()
        if root not in path.parents:
            raise ValueError('Document must remain under docs root')
        source = path.read_bytes()
        page, headings = markdown_page(source.decode('utf-8'), topic['document'])
        sections = []
        for section in topic['sections']:
            matches = [h for h in headings if h['level'] == 2 and h['text'].startswith(section['prefix'] + ' ')]
            if len(matches) != 1:
                raise ValueError('Missing or ambiguous note section: ' + section['prefix'])
            sections.append({'title': section['title'], 'href': 'notes/' + identifier + '.html#' + matches[0]['anchor']})
        matched = False
        for file, code in candidates:
            evidence = [{'term': term, 'line': code[:pattern.search(code).start()].count('\n') + 1} for term, pattern in patterns]
            reading['files'].setdefault(file['path'], []).append({'title': topic['title'], 'document': topic['document'], 'sections': sections, 'evidence': evidence})
            matched = True
        if matched:
            (out / 'notes').mkdir(exist_ok=True)
            (out / 'notes' / (identifier + '.html')).write_text(page, encoding='utf-8')
            reading['documents'].append({'document': topic['document'], 'sha256': hashlib.sha256(source).hexdigest()})
    return reading


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('map', type=Path, help='Existing saved map directory')
    parser.add_argument('--index', type=Path, required=True, help='projects/<id>/conspect_topics.json')
    parser.add_argument('--docs', type=Path, help='Docs root; default: docs/ beside the index')
    args = parser.parse_args()
    from project_map import render
    data = json.loads((args.map / 'map.json').read_text(encoding='utf-8'))
    semantic = args.map / 'semantic.json'
    notes = json.loads(semantic.read_text(encoding='utf-8')) if semantic.exists() else None
    reading = build_reading(data, args.map, args.index, args.docs)
    course_file = args.map / 'course.json'
    course = json.loads(course_file.read_text(encoding='utf-8')) if course_file.exists() else None
    (args.map / 'reading.json').write_text(json.dumps(reading, ensure_ascii=False, indent=2), encoding='utf-8')
    for name in ('index.html', 'map.html'):
        (args.map / name).write_text(render(data, notes, reading, course), encoding='utf-8')
    print(f'Reading companions: {len(reading["documents"])} notes, {len(reading["files"])} matched files')


if __name__ == '__main__':
    main()
