"""Controls for learning C# snippet warnings."""
from pathlib import Path
import tempfile
import unittest
from lint_layer import snippet_checks, main


class SnippetTests(unittest.TestCase):
    def check(self, source):
        with tempfile.TemporaryDirectory() as temp:
            skill = Path(temp) / 'plugin/skills/sample'
            path = skill / 'reference/example.md'
            path.parent.mkdir(parents=True)
            path.write_text(source, encoding='utf-8')
            hits = []
            snippet_checks([skill], lambda *args: hits.append(args))
            return hits

    def test_positive_tags_and_lines(self):
        for tag in ('csharp', 'cs', 'c#'):
            hits = self.check('Intro\n~~~' + tag + '\nvar x = 1;\nforeach (var item in items) {}\nvar (a, b) = pair;\n~~~\n')
            self.assertEqual(len(hits), 3)
            self.assertTrue(all(hit[0] == 'WARN' for hit in hits))
            self.assertEqual({hit[1] for hit in hits}, {
                'plugin/skills/sample/reference/example.md:3',
                'plugin/skills/sample/reference/example.md:4',
                'plugin/skills/sample/reference/example.md:5'})

    def test_allowed_console_and_anonymous_type(self):
        source = '~~~cs\nConsole.WriteLine("hello");\nSystem.Console.WriteLine();\nvar point = new { X = 1 };\nvar p2 = new{ Y = 2 };\n~~~\n'
        self.assertEqual(self.check(source), [])

    def test_non_code_and_identifiers(self):
        lines = [
            'int variable = 1;',
            'string s = "var x = 1;";',
            'string v = @"var x = 1; ""quoted""";',
            'string i = $"var x = 1;";',
            'string raw = ' + chr(34)*3 + 'var x = 1;' + chr(34)*3 + ';',
            '// var x = 1;',
            '/* var x = 1;\n */',
            'int @var = 1;', 'thing.var x = 1;',
        ]
        fence = chr(96)*3
        source = 'var outside = 1;\n' + fence + 'text\nvar ignored = 1;\n' + fence + '\n'
        source += fence + 'csharp\n' + '\n'.join(lines) + '\n' + fence
        self.assertEqual(self.check(source), [])

    def test_multiline_and_comments(self):
        hits = self.check('~~~~cs\n/* ignored\nvar x = 1; */\nstring s = @"ignored\nvar y = 2;";\nvar\n x = 1;\nchar c = ' + chr(39) + 'v' + chr(39) + ';\n~~~~\n')
        self.assertEqual([hit[1].rsplit(':', 1)[1] for hit in hits], ['6'])

    def test_other_fence_contains_csharp_fence(self):
        fence = chr(96)*3
        self.assertEqual(self.check('~~~~text\n' + fence + 'cs\nvar x = 1;\n' + fence + '\n~~~~'), [])

    def test_cli_exit_code(self):
        with tempfile.TemporaryDirectory() as temp:
            skill = Path(temp) / 'plugin/skills/sample'
            skill.mkdir(parents=True)
            (skill / 'SKILL.md').write_text('~~~cs\nint x = 1;\n~~~\n', encoding='utf-8')
            self.assertEqual(main([str(skill)]), 0)
            (skill / 'SKILL.md').write_text('~~~cs\nvar x = 1;\n~~~\n', encoding='utf-8')
            self.assertEqual(main([str(skill)]), 1)


if __name__ == '__main__':
    unittest.main()
