"""Isolated acceptance fixtures; never reads the student's project."""
import json
from pathlib import Path
import tempfile
import unittest
import sys
import subprocess
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from project_map import analyze, render, validate_notes, source_revision, map_directory_name, update_notes, parse_state

STATE = '''# demo — state

Last updated: 2026-11-17. Snapshot: main `abc1234`, clean.

## Next for the student

1. Something.

## Current lesson and gates

Lesson 04 (PlayerController). Optional homework on a branch.
- Criteria: no tipping over.
- Gates (lesson 04 / homework): code — not written · review — none · compile — unknown ·
  Play Mode — not reported · why — not asked.

## Choices
'''


class MapTests(unittest.TestCase):
    def test_snapshot_directory_identity(self):
        revision = {'commit': '139f3e012345', 'subject': 'Move docs and Claude skills!', 'dirty': False}
        self.assertEqual(map_directory_name('petPet', '2026-10-25T12:00:00+03:00', revision, 'abcdef012345'),
                         'petpet__2026-10-25__139f3e0__move-docs-and-claude-skills')
        revision['dirty'] = True
        self.assertEqual(map_directory_name('petPet', '2026-10-25', revision, 'abcdef012345'),
                         'petpet__2026-10-25__139f3e0__working__abcdef01')
        self.assertEqual(map_directory_name('petPet', '2026-10-25', None, 'abcdef012345'),
                         'petpet__2026-10-25__working__abcdef01')

    def test_source_revision_labels_and_unavailable_git(self):
        for status, dirty in [('', False), (' M Assets/Boot.cs\n?? Assets/New.cs', True)]:
            with patch('project_map.subprocess.run') as run:
                run.side_effect = [subprocess.CompletedProcess([], 0, stdout=value)
                                   for value in ['a' * 40, 'Source checkpoint', 'practice', status]]
                revision = source_revision(Path('source'))
                self.assertEqual(revision, {'commit': 'a' * 40, 'subject': 'Source checkpoint',
                                            'branch': 'practice', 'dirty': dirty})
        with patch('project_map.subprocess.run', side_effect=FileNotFoundError):
            self.assertIsNone(source_revision(Path('source')))

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'Assets').mkdir()
        (self.root / 'Assets/Boot.cs').write_text(
            'interface IService {}\nclass Service : IService {}\n'
            'class Boot {\n IService service;\n void Start() {\n'
            'service = new Service();\n service.Run();\n changed += Handler;\n }\n'
            '// new Fake();\n string text = "new Ghost() </script><img>";\n}\n', encoding='utf-8')

    def test_relationship_evidence_and_masking(self):
        data = analyze(self.root)
        self.assertEqual([n['name'] for n in data['nodes']], ['IService', 'Service', 'Boot'])
        creation = [e for e in data['edges'] if e['kind'] == 'creation-expression']
        self.assertEqual([(e['target_name'], e['line']) for e in creation], [('Service', 6)])
        self.assertEqual(creation[0]['targets'], ['Assets/Boot.cs:2'])
        self.assertTrue(any(e['kind'] == 'event-subscription-candidate' for e in data['edges']))
        self.assertTrue(any(e['resolution'] == 'unresolved' for e in data['edges']))
        for edge in data['edges']:
            self.assertLessEqual(edge['line'], data['files'][0]['lines'])

    def test_ambiguous_names_remain_ambiguous(self):
        (self.root / 'Other.cs').write_text('namespace Other { class Service {} }')
        edge = next(e for e in analyze(self.root)['edges'] if e['kind'] == 'creation-expression')
        self.assertEqual(edge['resolution'], 'ambiguous')
        self.assertEqual(len(edge['targets']), 2)

    def test_snapshot_invalidation_including_untracked_content(self):
        old = analyze(self.root)
        self.assertEqual(old['snapshot'], analyze(self.root)['snapshot'])
        (self.root / 'New.cs').write_text('class New {}')
        new = analyze(self.root)
        self.assertNotEqual(old['snapshot'], new['snapshot'])
        with self.assertRaises(ValueError):
            validate_notes(new, {'snapshot': old['snapshot']})

    def test_semantic_evidence_and_html_embedding(self):
        data = analyze(self.root)
        notes = {'snapshot': data['snapshot'], 'scenarios': [
            {'text': 'Статичний початок', 'status': 'inferred',
             'evidence': [{'file': 'Assets/Boot.cs', 'line': 5}]}]}
        validate_notes(data, notes)
        html = render(data, notes)
        self.assertNotIn('</script><img>', html)
        payload = html.split('const {data,notes,reading={},course={}}=', 1)[1]
        self.assertEqual(json.JSONDecoder().raw_decode(payload)[0]['data'], data)
        notes['scenarios'][0]['evidence'][0]['line'] = 999
        with self.assertRaises(ValueError):
            validate_notes(data, notes)

    def test_unity_guid_resolution_and_exclusions(self):
        guid = 'a' * 32
        (self.root / 'Assets/Boot.cs.meta').write_text('guid: ' + guid)
        (self.root / 'Assets/Main.unity').write_text('m_Script: {fileID: 11500000, guid: ' + guid + ', type: 3}')
        (self.root / 'Library').mkdir()
        (self.root / 'Library/Generated.cs').write_text('class Excluded {}')
        data = analyze(self.root)
        wire = next(w for w in data['wiring'] if w['kind'] == 'serialized-guid-reference')
        self.assertEqual(wire['asset_candidates'], ['Assets/Boot.cs'])
        self.assertNotIn('Excluded', [n['name'] for n in data['nodes']])

    def test_cli_artifacts_and_write_boundaries(self):
        script = Path(__file__).with_name('project_map.py')
        with tempfile.TemporaryDirectory() as output_parent:
            output = Path(output_parent) / 'map'
            command = [sys.executable, '-I', str(script), str(self.root), '--out', str(output)]
            run = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            data = json.loads((output / 'map.json').read_text(encoding='utf-8'))
            self.assertEqual(data['snapshot'], analyze(self.root)['snapshot'])
            self.assertTrue((output / 'index.html').is_file())
            self.assertTrue((output / 'map.html').is_file())
            ui = subprocess.run(['node', str(script.with_name('test_project_map_ui.js')),
                                 str(output / 'index.html')], capture_output=True, text=True)
            self.assertEqual(ui.returncode, 0, ui.stderr)
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            command[-1] = str(self.root / 'forbidden')
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertFalse((self.root / 'forbidden').exists())
            # Documented isolated run with reading companions must import its sibling module.
            topics = Path(output_parent) / 'topics.json'
            topics.write_text(json.dumps({'version': 1, 'topics': [{'id': 'none', 'title': 'None',
                'document': 'none.md', 'match_all': ['NoSuchApi'], 'sections': []}]}), encoding='utf-8')
            reading_output = Path(output_parent) / 'reading-map'
            run = subprocess.run([sys.executable, '-I', str(script), str(self.root), '--out', str(reading_output),
                                  '--topics', str(topics)], capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertTrue((reading_output / 'reading.json').is_file())

    def test_parse_state_lesson_and_gates(self):
        course = parse_state(STATE)
        self.assertEqual((course['lesson'], course['lesson_number'], course['updated']),
                         ('Lesson 04 (PlayerController)', '04', '2026-11-17'))
        self.assertEqual([(g['name'], g['value']) for g in course['gates']], [
            ('code', 'not written'), ('review', 'none'), ('compile', 'unknown'),
            ('Play Mode', 'not reported'), ('why', 'not asked')])
        with self.assertRaises(ValueError):
            parse_state('# no sections\n')

    def test_state_cli_and_roadmap_lesson(self):
        data = analyze(self.root)
        notes = {'snapshot': data['snapshot'], 'roadmap': [{'text': 'Зроблено', 'status': 'observed', 'lesson': '04',
                 'evidence': [{'file': 'Assets/Boot.cs', 'line': 5}]}]}
        validate_notes(data, notes)
        notes['roadmap'][0]['lesson'] = 4
        with self.assertRaises(ValueError):
            validate_notes(data, notes)
        script = Path(__file__).with_name('project_map.py')
        with tempfile.TemporaryDirectory() as parent:
            state = Path(parent) / 'state.md'
            state.write_text(STATE, encoding='utf-8')
            out = Path(parent) / 'map'
            run = subprocess.run([sys.executable, '-I', str(script), str(self.root), '--out', str(out), '--state', str(state)],
                                 capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(json.loads((out / 'course.json').read_text(encoding='utf-8'))['lesson_number'], '04')
            html = (out / 'index.html').read_text(encoding='utf-8')
            payload = json.JSONDecoder().raw_decode(html.split('const {data,notes,reading={},course={}}=', 1)[1])[0]
            self.assertEqual(payload['course']['gates'][3]['name'], 'Play Mode')
            self.assertIn('self-check-toggle', html)
            self.assertIn('course-card', html)
            ui = subprocess.run(['node', str(script.with_name('test_project_map_ui.js')), str(out / 'index.html')],
                                capture_output=True, text=True)
            self.assertEqual(ui.returncode, 0, ui.stderr)
            state.write_text('# empty\n', encoding='utf-8')
            bad = subprocess.run([sys.executable, '-I', str(script), str(self.root), '--out', str(Path(parent) / 'bad'),
                                  '--state', str(state)], capture_output=True)
            self.assertNotEqual(bad.returncode, 0)
            self.assertFalse((Path(parent) / 'bad').exists())

    def test_update_carries_unchanged_items_and_marks_changed_stale(self):
        (self.root / 'Assets/Other.cs').write_text('class Other {\n void Go() {}\n}\n', encoding='utf-8')
        old = analyze(self.root)
        old_notes = {'snapshot': old['snapshot'],
            'responsibilities': [
                {'text': 'Boot стартує', 'status': 'observed', 'evidence': [{'file': 'Assets/Boot.cs', 'line': 5}]},
                {'text': 'Other йде', 'status': 'inferred', 'parts': [{'text': 'Other', 'refs': [1]}, {'text': ' йде'}],
                 'evidence': [{'file': 'Assets/Boot.cs', 'line': 2}, {'file': 'Assets/Other.cs', 'line': 2}]}],
            'scenarios': [{'text': 'Other зник', 'status': 'observed', 'evidence': [{'file': 'Assets/Other.cs', 'line': 3}]}],
            'flow': {'nodes': [{'id': 'a', 'file': 'Assets/Boot.cs', 'line': 5}], 'edges': []}}
        validate_notes(old, old_notes)
        (self.root / 'Assets/Other.cs').write_text('class Other {\n void Go() { Run(); }\n}\n', encoding='utf-8')
        new = analyze(self.root)
        notes, summary = update_notes(old, old_notes, new)
        validate_notes(new, notes)
        self.assertEqual(notes['snapshot'], new['snapshot'])
        self.assertEqual(notes['updated_from']['snapshot'], old['snapshot'])
        self.assertEqual(notes['responsibilities'][0], old_notes['responsibilities'][0])
        changed = notes['responsibilities'][1]
        self.assertEqual((changed['status'], changed['previous_status'], changed['stale_files']),
                         ('stale', 'inferred', ['Assets/Other.cs']))
        self.assertEqual(changed['parts'][0]['refs'], [1])
        self.assertEqual((summary['carried'], summary['stale'], summary['flow']), (1, 2, 'carried'))
        self.assertEqual(old_notes['responsibilities'][1]['status'], 'inferred', 'old notes must stay untouched')
        # The file disappears: its evidence is dropped, the item stays for manual review, a stale item stays stale.
        (self.root / 'Assets/Other.cs').unlink()
        newer = analyze(self.root)
        again, summary = update_notes(new, notes, newer)
        validate_notes(newer, again)
        self.assertEqual(again['responsibilities'][1]['evidence'], [{'file': 'Assets/Boot.cs', 'line': 2}])
        self.assertEqual(again['responsibilities'][1]['parts'][0]['refs'], [])
        self.assertEqual(again['responsibilities'][1]['previous_status'], 'inferred')
        self.assertEqual(again['scenarios'][0]['evidence'], [])
        self.assertEqual(summary['stale'], 2)

    def test_update_cli_and_moved_flow(self):
        script = Path(__file__).with_name('project_map.py')
        with tempfile.TemporaryDirectory() as parent:
            old = Path(parent) / 'old'
            self.assertEqual(subprocess.run([sys.executable, '-I', str(script), str(self.root), '--out', str(old)],
                                            capture_output=True).returncode, 0)
            data = json.loads((old / 'map.json').read_text(encoding='utf-8'))
            (old / 'semantic.json').write_text(json.dumps({'snapshot': data['snapshot'],
                'roadmap': [{'text': 'План', 'status': 'planned', 'evidence': [{'file': 'Assets/Boot.cs', 'line': 12}]}],
                'flow': {'nodes': [{'id': 'a', 'file': 'Assets/Boot.cs', 'line': 12}], 'edges': []}}), encoding='utf-8')
            (self.root / 'Assets/Boot.cs').write_text('class Boot {}\n', encoding='utf-8')
            new = Path(parent) / 'new'
            run = subprocess.run([sys.executable, '-I', str(script), str(self.root), '--out', str(new), '--update', str(old)],
                                 capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(run.returncode, 0, run.stderr)
            summary = json.loads(run.stdout)['update']
            self.assertEqual((summary['carried'], summary['stale'], summary['flow']), (0, 1, 'moved to stale_flow'))
            notes = json.loads((new / 'semantic.json').read_text(encoding='utf-8'))
            self.assertNotIn('flow', notes)
            self.assertEqual(notes['roadmap'][0]['status'], 'stale')
            self.assertIn('потребує перевірки', (new / 'index.html').read_text(encoding='utf-8'))
            ui = subprocess.run(['node', str(script.with_name('test_project_map_ui.js')), str(new / 'index.html')],
                                capture_output=True, text=True)
            self.assertEqual(ui.returncode, 0, ui.stderr)
            refused = subprocess.run([sys.executable, '-I', str(script), str(self.root), '--out', str(Path(parent) / 'x'),
                                      '--update', str(Path(parent) / 'missing')], capture_output=True)
            self.assertNotEqual(refused.returncode, 0)
            self.assertFalse((Path(parent) / 'x').exists())

    def test_notes_keep_saved_snapshot_identity(self):
        script = Path(__file__).with_name('project_map.py')
        def cli(*args):
            return subprocess.run([sys.executable, '-I', str(script), str(self.root), *map(str, args)],
                                  capture_output=True, text=True)
        with tempfile.TemporaryDirectory() as parent:
            saved = Path(parent) / 'saved'
            self.assertEqual(cli('--out', saved, '--project', 'demo').returncode, 0)
            data = json.loads((saved / 'map.json').read_text(encoding='utf-8'))
            # Values no current run could produce: the result must come from the saved map, not Git or the clock.
            data['captured_at'] = '2020-01-02T03:04:05+00:00'
            data['source_revision'] = {'commit': 'a' * 40, 'subject': 'Saved subject', 'branch': 'saved', 'dirty': False}
            (saved / 'map.json').write_text(json.dumps(data), encoding='utf-8')
            notes = saved / 'semantic.json'
            notes.write_text(json.dumps({'snapshot': data['snapshot'], 'scenarios': [{'text': 'Початок',
                'status': 'inferred', 'evidence': [{'file': 'Assets/Boot.cs', 'line': 5}]}]}), encoding='utf-8')
            run = cli('--out-parent', Path(parent) / 'maps', '--notes', notes)
            self.assertEqual(run.returncode, 0, run.stderr)
            output = Path(json.loads(run.stdout)['output'])
            self.assertEqual(output.name, 'demo__2020-01-02__aaaaaaa__saved-subject')
            result = json.loads((output / 'map.json').read_text(encoding='utf-8'))
            for key in ('project', 'captured_at', 'source_revision'):
                self.assertEqual(result[key], data[key])
            self.assertNotEqual(cli('--out', Path(parent) / 'other', '--project', 'other', '--notes', notes).returncode, 0)
            data['snapshot'] = '0' * 64
            (saved / 'map.json').write_text(json.dumps(data), encoding='utf-8')
            self.assertNotEqual(cli('--out', Path(parent) / 'foreign', '--notes', notes).returncode, 0)
            self.assertFalse((Path(parent) / 'other').exists() or (Path(parent) / 'foreign').exists())


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--demo-out':
        output = Path(sys.argv[2])
        output.mkdir(parents=True, exist_ok=False)
        fixture = MapTests()
        fixture.setUp()
        try:
            data = analyze(fixture.root)
            notes = {'snapshot': data['snapshot'], 'responsibilities': [{
                'text': 'Тестовий Boot: поле сервісу й метод Start; це штучний fixture, не petPet і не перевірений Unity-компонент.',
                'status': 'observed', 'evidence': [{'file': 'Assets/Boot.cs', 'line': 3}]}],
                'scenarios': [{
                    'text': 'Якщо Start викликано: створюється Service → зберігається у полі → є виклик Run → підписка changed. Зворотне повернення після Run залежить від невідомої реалізації; Run, changed і Handler не визначені у fixture. Компіляція та виконання не підтверджені.',
                    'status': 'unresolved', 'evidence': [{'file': 'Assets/Boot.cs', 'line': i} for i in (5, 6, 7, 8)]}]}
            validate_notes(data, notes)
            (output / 'map.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
            (output / 'semantic.json').write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding='utf-8')
            (output / 'index.html').write_text(render(data, notes), encoding='utf-8')
            print('Synthetic fixture only: ' + str(output / 'index.html'))
        finally:
            fixture.doCleanups()
        sys.exit(0)
    unittest.main()
