"""Controls for the PreToolUse learning guard: decisions, not wording."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from guard import decide, GIT_WRITE

HERE = os.path.dirname(os.path.abspath(__file__))


class GitTests(unittest.TestCase):
    def test_commit_and_push_are_found(self):
        for command in ('git commit -m "x"', 'git push', 'cd /f/kit && git add a && git commit -m t',
                        'git -C "F:\\claude\\learning kit" commit -m t', 'git -c user.name=x commit',
                        'git --no-pager push origin main', '"C:\\Program Files\\Git\\bin\\git.exe" push',
                        'GIT commit'):
            self.assertTrue(GIT_WRITE.search(command), command)

    def test_other_git_commands_pass(self):
        for command in ('git status -sb', 'git log --oneline --grep commit', 'git diff HEAD~1',
                        'git commit-tree', 'git fetch', 'legit commit', 'git add -A',
                        'git show HEAD:push.md'):
            self.assertFalse(GIT_WRITE.search(command), command)

    def test_shell_decisions(self):
        for tool in ('Bash', 'PowerShell'):
            self.assertEqual(decide({'tool_name': tool, 'tool_input': {'command': 'git push'}})[0], 'deny')
            self.assertIsNone(decide({'tool_name': tool, 'tool_input': {'command': 'git status'}}))
        self.assertIsNone(decide({'tool_name': 'Read', 'tool_input': {'command': 'git push'}}))


class DocsCommitTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.kit = os.path.join(self.temp.name, 'kit')
        for path in ('plugin/RULES.md', 'projects/demo/docs/Notes/A.md', 'projects/demo/state.md',
                     'student/profile.md', 'plugin/tools/guard.py'):
            full = os.path.join(self.kit, path)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, 'w', encoding='utf-8') as file:
                file.write('x')
        self.git('init', '-q')

    def tearDown(self):
        self.temp.cleanup()

    def git(self, *args):
        subprocess.run(['git', '-C', self.kit, *args], check=True, capture_output=True)

    def allowed(self, rest='commit -m "Docs: x"', repo=None):
        command = f'git -C "{repo or self.kit}" {rest}'
        return decide({'tool_name': 'Bash', 'cwd': self.temp.name, 'tool_input': {'command': command}}) is None

    def test_documentation_passes(self):
        self.git('add', 'projects', 'student')
        self.assertTrue(self.allowed())
        self.assertTrue(self.allowed('commit -m "Docs: x" -m "Co-Authored-By: A <a@b.c>"'))

    def test_nothing_staged_is_denied(self):
        self.assertFalse(self.allowed())

    def test_any_other_staged_file_is_denied(self):
        self.git('add', 'projects', 'plugin/tools/guard.py')
        self.assertFalse(self.allowed())

    def test_rules_are_not_documentation(self):
        self.git('add', 'plugin/RULES.md')
        self.assertFalse(self.allowed())

    def test_other_forms_are_denied(self):
        self.git('add', 'projects')
        for rest in ('push', 'commit -am "x"', 'commit --amend -m "x"', 'commit -m "x" && git push',
                     'commit -m "x"; git push', 'commit -m "$(git push)"', 'commit -m "x" plugin',
                     'commit --no-verify -m "x"', 'commit'):
            self.assertFalse(self.allowed(rest), rest)

    def test_another_repository_is_denied(self):
        self.git('add', 'projects')
        os.remove(os.path.join(self.kit, 'plugin', 'RULES.md'))
        self.assertFalse(self.allowed())


class EditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = self.temp.name
        self.project = os.path.join(root, 'project')
        self.data = os.path.join(root, 'kit', 'projects', 'demo')
        os.makedirs(os.path.join(self.project, 'Assets', 'Code'))
        os.makedirs(os.path.join(self.data, 'docs'))
        with open(os.path.join(self.project, 'CLAUDE.local.md'), 'w', encoding='utf-8') as file:
            file.write(f'learning project: demo\ndata: {self.data}\nmath book: F:\\book\n')

    def tearDown(self):
        self.temp.cleanup()

    def decision(self, target, tool='Edit', cwd=None, key='file_path'):
        result = decide({'tool_name': tool, 'cwd': cwd or self.project, 'tool_input': {key: target}})
        return result[0] if result else None

    def test_student_documents_ask(self):
        target = os.path.join(self.data, 'docs', 'Lessons', '05.md')
        for tool in ('Edit', 'Write', 'MultiEdit'):
            self.assertEqual(self.decision(target, tool), 'ask')

    def test_project_code_asks(self):
        self.assertEqual(self.decision(os.path.join(self.project, 'Assets', 'Code', 'Player.cs')), 'ask')
        self.assertEqual(self.decision(os.path.join('Assets', 'Code', 'Player.cs')), 'ask')  # relative
        self.assertEqual(self.decision(os.path.join(self.project, 'a.ipynb'), 'NotebookEdit',
                                       key='notebook_path'), 'ask')

    def test_no_prompt_modes_deny(self):
        target = os.path.join(self.project, 'Assets', 'Code', 'Player.cs')
        document = os.path.join(self.data, 'docs', '05.md')
        for mode in ('auto', 'bypassPermissions', 'dontAsk'):
            for path in (target, document):
                result = decide({'tool_name': 'Write', 'cwd': self.project, 'permission_mode': mode,
                                 'tool_input': {'file_path': path}})
                self.assertEqual(result[0], 'deny', (mode, path))
        for mode in ('default', 'acceptEdits', 'plan', None):
            result = decide({'tool_name': 'Write', 'cwd': self.project, 'permission_mode': mode,
                             'tool_input': {'file_path': target}})
            self.assertEqual(result[0], 'ask', mode)
        allowed = decide({'tool_name': 'Write', 'cwd': self.project, 'permission_mode': 'auto',
                          'tool_input': {'file_path': os.path.join(self.project, 'CLAUDE.local.md')}})
        self.assertIsNone(allowed)

    def test_project_root_is_found_from_a_subfolder(self):
        cwd = os.path.join(self.project, 'Assets')
        self.assertEqual(self.decision(os.path.join(self.project, 'Assets', 'Code', 'A.cs'), cwd=cwd), 'ask')

    def test_allowed_places(self):
        for target in (os.path.join(self.project, 'CLAUDE.local.md'),
                       os.path.join(self.project, '.claude', 'settings.local.json'),
                       os.path.join(self.project, '.git', 'info', 'exclude'),
                       os.path.join(self.data, 'state.md'),
                       os.path.join(self.data, 'lessons', '05.md'),
                       os.path.join(self.temp.name, 'scratch', 'x.py')):
            self.assertIsNone(self.decision(target), target)

    def test_not_a_learning_project(self):
        other = os.path.join(self.temp.name, 'other')
        os.makedirs(other)
        self.assertIsNone(self.decision(os.path.join(other, 'A.cs'), cwd=other))
        self.assertIsNone(decide({'tool_name': 'Edit', 'cwd': self.project, 'tool_input': {}}))


class ProcessTests(unittest.TestCase):
    def run_guard(self, payload):
        result = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'guard.py')],
                                input=payload.encode('utf-8'), capture_output=True)
        self.assertEqual(result.returncode, 0)
        return result.stdout.decode('utf-8')

    def test_hook_json(self):
        output = json.loads(self.run_guard(json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'git push'}})))
        self.assertEqual(output['hookSpecificOutput']['hookEventName'], 'PreToolUse')
        self.assertEqual(output['hookSpecificOutput']['permissionDecision'], 'deny')

    def test_ukrainian_reason_survives_a_windows_pipe(self):
        with tempfile.TemporaryDirectory() as project:
            with open(os.path.join(project, 'CLAUDE.local.md'), 'w', encoding='utf-8') as file:
                file.write(f'data: {os.path.join(project, "data")}\n')
            payload = {'tool_name': 'Edit', 'cwd': project,
                       'tool_input': {'file_path': os.path.join(project, 'A.cs')}}
            output = json.loads(self.run_guard(json.dumps(payload)))
        self.assertEqual(output['hookSpecificOutput']['permissionDecision'], 'ask')

    def test_nothing_to_say(self):
        self.assertEqual(self.run_guard(json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'ls'}})), '')

    def test_broken_payload_is_a_visible_warning(self):
        self.assertIn('systemMessage', json.loads(self.run_guard('{not json')))


if __name__ == '__main__':
    unittest.main()
