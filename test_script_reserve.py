from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import json
import os
import generate_script as g


class ReserveTests(TestCase):
    def test_all_stories(self):
        history = []
        for story in g.candidates():
            result = g.checked_story(story, history)
            self.assertEqual(len(result['scenes']), 16)
            history.append(result)
        self.assertEqual(len(history), 3)

    def test_recovery_and_invalid_draft(self):
        for mode in ('explicit', 'retry', 'invalid'):
            with self.subTest(mode=mode), TemporaryDirectory() as folder, patch.dict(
                 os.environ, DARK_RESERVE_ONLY=str(mode=='explicit').lower(),
                 GITHUB_RUN_ATTEMPT='2' if mode=='retry' else '1'), patch.object(
                 g,'SCRIPT_FILE',Path(folder)/'script.json'), patch.object(
                 g,'load_history',return_value=[next(g.candidates())]), patch.object(
                 g,'draft',return_value={'scenes':[]}) as draft:
                story=g.generate_script()
                self.assertEqual(draft.call_count, int(mode=='invalid'))
                self.assertEqual(story['origin'],'local-reserve')
                self.assertEqual(story['title'],list(g.candidates())[1]['title'])
                self.assertEqual(story, json.loads(g.SCRIPT_FILE.read_text()))

    def test_do_not_repeat(self):
        with patch.dict(os.environ,DARK_RESERVE_ONLY='true'), patch.object(
                g,'load_history',return_value=list(g.candidates())):
            with self.assertRaises(RuntimeError):
                g.generate_script()

    def test_passive_bystander_only(self):
        for action in ('standing','working'):
            story=next(g.candidates())
            chars=story['scenes'][1]['characters']
            chars.append(dict(chars[0],character_id='B',action=action,x=.72))
            if action=='working':
                with self.assertRaises(ValueError):
                    g.checked_story(story,[])
            else:
                self.assertEqual(len(g.checked_story(story,[])['scenes'][1]['characters']),1)
