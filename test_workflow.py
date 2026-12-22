"""Offline workflow contracts for credential isolation and V7 production."""
from pathlib import Path
import re
import unittest

WORKFLOW = (Path(__file__).parent / '.github/workflows/daily_shorts.yml').read_text()
GENERATION = {'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'FISH_API_KEY'}
UPLOAD = {'YOUTUBE_CLIENT_ID', 'YOUTUBE_CLIENT_SECRET', 'YOUTUBE_CHANNEL_ID', 'YOUTUBE_REFRESH_TOKEN'}


class WorkflowTests(unittest.TestCase):
    def test_secret_scope(self):
        header, *jobs = WORKFLOW.split('  generate-short:\n')[1].split('      - name: ')
        self.assertNotIn('secrets.', header)
        allowed = {'Check OpenAI image model': {'OPENAI_API_KEY'},
                   'Generate DarkPsychologyyy V7 Short': GENERATION,
                   'Upload to YouTube': UPLOAD}
        seen = {}
        for job in jobs:
            title = job.splitlines()[0]
            refs = set(re.findall(r'secrets\.(\w+) }}', job))
            if refs:
                seen[title] = refs
        self.assertEqual(seen, allowed)
        validation = next(j for j in jobs if j.startswith('Validate production settings'))
        self.assertEqual(set(re.findall(r"secrets\.(\w+) != ''", validation)), GENERATION | UPLOAD)

    def test_upload_order(self):
        reserve = WORKFLOW.index('Reserve upload before contacting YouTube')
        upload = WORKFLOW.index('Upload to YouTube')
        confirm = WORKFLOW.index('Confirm upload and save topic history')
        self.assertLess(reserve, upload)
        self.assertLess(upload, confirm)
        self.assertIn('test_location_backgrounds test_direct', WORKFLOW)

    def test_only_current_v7_generation(self):
        self.assertNotIn('2026-12-21-08', WORKFLOW)
        self.assertNotIn('actions/download-artifact', WORKFLOW)
        self.assertEqual(WORKFLOW.count('- name: Generate DarkPsychologyyy V7 Short'), 1)
        self.assertIn('python -u generate_short.py', WORKFLOW)
