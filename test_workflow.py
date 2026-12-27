"""Offline contracts for the publishing workflows: secrets only where they are needed, one upload, no paid service."""
from pathlib import Path
import re
import unittest

FLOWS = Path(__file__).parent / '.github/workflows'
DAILY, FILM, CHECK = ((FLOWS / n).read_text() for n in ('daily_shorts.yml', 'long-film.yml', 'check-episodes.yml'))
UPLOAD = {'YOUTUBE_CLIENT_ID', 'YOUTUBE_CLIENT_SECRET', 'YOUTUBE_CHANNEL_ID', 'YOUTUBE_REFRESH_TOKEN'}


class WorkflowTests(unittest.TestCase):
    def test_secret_scope(self):
        header, *steps = DAILY.split('  generate-short:\n')[1].split('      - name: ')
        self.assertNotIn('secrets.', header)
        seen = {s.splitlines()[0]: set(re.findall(r'secrets\.(\w+) }}', s)) for s in steps if 'secrets.' in s}
        self.assertEqual(seen, {'Verify the channel and choose the next episode': UPLOAD, 'Upload to YouTube': UPLOAD, 'Set covers that YouTube refused earlier': UPLOAD})
        self.assertNotIn('secrets.', CHECK)
        for text in (DAILY, FILM, CHECK):
            for paid in ('OPENAI', 'ANTHROPIC', 'FISH_API'):
                self.assertNotIn(paid, text)

    def test_upload_order(self):
        order = [DAILY.index(s) for s in ('Verify the channel', 'Make the video', 'Reserve upload before contacting YouTube', 'Upload to YouTube', 'Confirm upload in the ledger', 'Save the delivery receipt')]
        self.assertEqual(order, sorted(order))
        self.assertEqual(DAILY.count('publish.py upload'), 1)
        self.assertEqual(FILM.count('publish.py upload'), 1)
        self.assertLess(FILM.index('publish.py reserve'), FILM.index('publish.py upload'))

    def test_schedule_is_unchanged(self):
        self.assertEqual(re.findall(r"cron: '([^']+)'", DAILY), ['37 2 * * *', '17 5 * * *', '17 8 * * *', '17 13 * * *', '17 16 * * *', '17 19 * * *'])


if __name__ == '__main__':
    unittest.main()
