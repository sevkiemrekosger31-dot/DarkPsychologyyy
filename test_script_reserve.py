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
        self.assertEqual(len(history), 5)

    def test_relationship_stories_have_distinct_sets_and_visible_interactions(self):
        episodes = [g.checked_story(x, []) for x in list(g.candidates())[3:]]
        self.assertEqual([s['category'] for s in episodes],
                         ['Marriage and Relationships', 'Family and Parenthood'])
        locations = set()
        for story in episodes:
            self.assertTrue(85 <= story['word_count'] <= 105)
            self.assertEqual(story['location_count'], 2)
            self.assertNotRegex(story['full_narration'].lower(), r'\b(notes?|notebooks?|letters?)\b')
            speakers = set()
            for scene in story['scenes']:
                locations.add(scene['location_id'])
                self.assertFalse({'phone', 'notebook'} & set(scene['procedural_props']))
                if '“' in scene['narration']:
                    speakers.add(scene['characters'][scene['focus_character']]['character_id'])
            self.assertEqual(speakers, {'A', 'B'})
        self.assertEqual(len(locations), 4)

    def test_relationship_screen_direction_and_final_gestures(self):
        couple, family = [g.checked_story(x, [])['scenes'] for x in list(g.candidates())[3:]]
        def facing(scene):
            return [c['facing'] for c in scene['characters'] if c['action'] == 'walking']
        self.assertEqual(facing(couple[5]), [1])
        self.assertEqual(facing(couple[6]), [1])
        self.assertEqual(facing(couple[8]), [-1])
        self.assertEqual(facing(family[2]), [-1])
        self.assertEqual(facing(family[5]), [-1])
        self.assertEqual(facing(family[12]), [1, 1])
        for scene, action in ((couple[-1], 'holding hands'), (family[-2], 'crying'), (family[-1], 'hugging')):
            self.assertEqual([c['action'] for c in scene['characters']], [action, action])
            self.assertEqual([c['facing'] for c in scene['characters']], [1, -1])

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
