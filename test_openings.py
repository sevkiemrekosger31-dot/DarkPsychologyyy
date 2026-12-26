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
    def test_new_title_cannot_hide_an_old_payoff(self):
        a = "Two friends quietly cancel their holiday when rent doubles overnight"
        row = dict(title="Old title", topic=a, closing="We moved two chairs and finally sat down together again.")
        story = dict(title="New title", topic="The bakery opens", scenes=[
            dict(narration="I came home from work."), dict(narration="We moved two chairs"),
            dict(narration="and finally sat down together again!")])
        self.assertTrue(g.already_used(story, [row]))
        story["scenes"][-1]["narration"] = "to let the delivery driver through."
        self.assertFalse(g.already_used(story, [row]))
        story["topic"] = a.replace("quietly ", "")
        self.assertTrue(g.already_used(story, [row]))

    def test_animation_disclosure(self):
        import generate_short as video
        with TemporaryDirectory() as tmp, patch.object(video, "OUTPUT", Path(tmp)):
            meta = json.loads(video.create_metadata(next(g.candidates())).read_text())
            self.assertTrue(meta["containsSyntheticMedia"])
            self.assertIn("AI narration", meta["description"])
            self.assertEqual(meta["privacyStatus"], "private")

    def test_description_follows_the_narration_and_survives_empty_copy(self):
        import generate_short as video
        from upload_youtube import load_metadata
        with TemporaryDirectory() as tmp, patch.object(video, "OUTPUT", Path(tmp)):
            story = next(g.candidates())
            for bad in (None, ' ', '#Shorts', 'A train crossed the mountains at dawn with a shipment of mail.'):
                story['description'] = bad
                (Path(tmp)/'script.json').write_text(json.dumps(story))
                path = video.create_metadata(story)
                meta = load_metadata(path)
                self.assertTrue(meta['description'].startswith(story['scenes'][0]['narration']))
                self.assertIn('#Shorts', meta['description'])
                meta['description'] = 'Wrong story.'
                path.write_text(json.dumps(meta))
                self.assertRaises(ValueError, load_metadata, path)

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
            self.assertEqual(records[0]['closing'],g.closing_line(story))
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

    def test_dinner_timer_and_caption_layout(self):
        import direct
        first=next(g.candidates())
        with TemporaryDirectory() as folder, patch.dict(
                os.environ,DARK_RESERVE_ONLY='false',GITHUB_RUN_ATTEMPT='1',GITHUB_EVENT_NAME='schedule'), patch.object(
                g,'SCRIPT_FILE',Path(folder)/'story.json'), patch.object(
                g,'load_history',return_value=[first]), patch.object(g,'draft') as draft:
            story=g.generate_script()
            draft.assert_not_called()
            self.assertEqual(story['origin'],'directed')
            film=direct.build(story,{s['id']:dict(start=i*3) for i,s in enumerate(story['scenes'])},1,48)
            self.assertEqual(film['shots'][0]['message'],['Dinner','20:00'])
            self.assertEqual(film['shots'][-1]['message'],['Timer','Off'])
            self.assertEqual(film['shots'][8]['speaker'],'B')
            self.assertTrue(g.already_used(story,[story]))
        config=g.load_config()
        self.assertEqual(g.select_category(config,[first,first])['name'],'Marriage and Relationships')
        for script in g.candidates():
            for s in script['scenes']:
                words=s['narration'].split()
                self.assertEqual([w for a,b in direct.groups(words) for w in words[a:b]],words)
        words='I caught the early train.'.split()
        self.assertEqual([' '.join(words[a:b]) for a,b in direct.groups(words)],['I caught','the early train.'])
