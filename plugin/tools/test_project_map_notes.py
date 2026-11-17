"""Offline note links: matching, rendering, snapshot identity and document integrity."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from project_map import render
from project_map_notes import build_reading, markdown_page, inline


class ReadingTests(unittest.TestCase):
    def test_inline_code_with_embedded_backticks(self):
        self.assertEqual(inline('``ListBuilder`1[[System.__Canon, …]]`` у `Stack overflow`'),
                         '<code>ListBuilder`1[[System.__Canon, …]]</code> у <code>Stack overflow</code>')
        self.assertEqual(inline('`` `1 ``'), '<code>`1</code>')
        self.assertEqual(inline('`Type` / ``Box`1[System.Int32]``'),
                         '<code>Type</code> / <code>Box`1[System.Int32]</code>')
        self.assertEqual(inline('``line\nbreak``'), '<code>line break</code>')

    def test_markdown_code_tables_and_unsafe_content(self):
        text = '# Note\n\n## 2. Constructors\n\n| API | Result |\n|---|---|\n| `GetConstructors()` | **array** |\n\n```cs\nType t = typeof(X);\n<script>alert(1)</script>\n```\n\n[bad](javascript:evil)\n'
        page, headings = markdown_page(text, 'Note.md')
        self.assertIn('<table>', page)
        self.assertIn('<code>GetConstructors()</code>', page)
        self.assertIn('Type t = typeof(X);', page)
        self.assertIn('&lt;script&gt;', page)
        self.assertNotIn('<script>', page)
        self.assertNotIn('href="javascript:', page)
        self.assertIn('id="' + headings[1]['anchor'] + '"', page)

    def test_matches_real_code_and_keeps_documents_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / 'docs'; docs.mkdir()
            note = docs / 'Note.md'; note.write_text('# Note\n\n## 2. Constructors\nText', encoding='utf-8')
            digest = hashlib.sha256(note.read_bytes()).hexdigest()
            index = root / 'index.json'
            topic = {'id': 'reflection', 'title': 'Reflection', 'document': 'Note.md', 'match_all': ['GetConstructors', 'Invoke'], 'sections': [{'prefix': '2.', 'title': 'Constructors'}]}
            index.write_text(json.dumps({'version': 1, 'topics': [topic]}), encoding='utf-8')
            data = {'snapshot': 'example', 'files': [
                {'path': 'Real.cs', 'source': 'Type t;\nt.GetConstructors()[0].Invoke(args);'},
                {'path': 'Comment.cs', 'source': '// GetConstructors Invoke\nstring s="GetConstructors Invoke";'},
                {'path': 'Partial.cs', 'source': 't.Invoke(args);'}]}
            reading = build_reading(data, root, index, docs)
            self.assertEqual(list(reading['files']), ['Real.cs'])
            self.assertEqual(reading['files']['Real.cs'][0]['evidence'][0]['line'], 2)
            href = reading['files']['Real.cs'][0]['sections'][0]['href']
            file, fragment = href.split('#')
            self.assertIn('id="' + fragment + '"', (root / file).read_text(encoding='utf-8'))
            self.assertEqual(hashlib.sha256(note.read_bytes()).hexdigest(), digest)
            self.assertEqual(reading['documents'][0]['sha256'], digest)
            with self.assertRaises(ValueError):
                render({'snapshot': 'another'}, {}, reading)
            topic['sections'][0]['prefix'] = '404.'
            index.write_text(json.dumps({'version': 1, 'topics': [topic]}), encoding='utf-8')
            with self.assertRaises(ValueError):
                build_reading(data, root, index, docs)


if __name__ == '__main__':
    unittest.main()
