"""Offline regression tests for openings repeated across different titles."""
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, patch
import generate_script as g


class OpeningTests(TestCase):
    def test_archived_opening_across_cuts(self):
        for first, second in (
            ('She almost threw it away.', 'Another room.'),
            ('“He ALMOST threw', 'it away!”'),
            ('I almost threw it away today.', 'Then I stopped.'),
        ):
            with self.subTest(first=first):
                draft = next(g.candidates())
                draft['scenes'][0]['narration'] = first
                draft['scenes'][1]['narration'] = second
                with self.assertRaisesRegex(ValueError, 'Duplicate opening'):
                    g.checked_story(draft, [])

    def test_changed_story_can_share_three_words(self):
        draft = next(g.candidates())
        draft['scenes'][0]['narration'] = 'She almost threw a party.'
        g.checked_story(draft, [{'title':'Older title','topic':'Older premise'}])

    def test_confirmed_video_saves_its_opening_once(self):
        # Run the real history function with no API clients or credentials.
        modules = {module:Mock() for module in (
            'google.oauth2.credentials','google.auth.transport.requests',
            'googleapiclient.discovery','googleapiclient.http','googleapiclient.errors')}
        with patch.dict(sys.modules,modules), TemporaryDirectory() as folder:
            import upload_youtube as uploader
            root=Path(folder)
            output=root/'output'
            output.mkdir()
            story=next(g.candidates())
            (output/'script.json').write_text(json.dumps(story))
            with patch.object(uploader,'BASE',root), patch.object(uploader,'OUTPUT',output):
                uploader.update_topic_history('demo')
                uploader.update_topic_history('demo')
            records=json.loads((root/'topic_history.json').read_text())
            self.assertEqual(len(records),1)
            self.assertEqual(records[0]['opening'],g.opening_line(story))
            self.assertNotIn('video_id',g.prompt_history(records)[0])
            story.update(title='A different title',topic='A different topic')
            self.assertTrue(g.already_used(story,records))

    def test_rejected_draft_uses_fresh_backup_without_retry(self):
        first=next(g.candidates())
        previous=dict(title='Previously published title',topic='Previous premise',
                      opening=g.opening_line(first))
        with TemporaryDirectory() as folder, patch.dict(
             os.environ,DARK_RESERVE_ONLY='false',GITHUB_RUN_ATTEMPT='1'), patch.object(
             g,'SCRIPT_FILE',Path(folder)/'story.json'), patch.object(
             g,'load_history',return_value=[previous]), patch.object(
             g,'draft',return_value=first) as draft:
            result=g.generate_script()
            self.assertEqual(result['origin'],'local-reserve')
            self.assertNotEqual(g.opening_line(result),previous['opening'])
            draft.assert_called_once()
