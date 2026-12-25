"""Offline checks of free-only narration and retry selection."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import generate_script as scripts
import voice_engine as v


def reply(status, reason="", audio=b""):
    result = v.requests.Response()
    result.status_code = status
    result._content = audio or json.dumps({"message": reason}).encode()
    return result


class VoiceTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.clip = subprocess.check_output([
            "ffmpeg", "-v", "error", "-f", "lavfi", "-i", "sine=frequency=450:duration=0.65",
            "-f", "mp3", "-"
        ])

    def setUp(self):
        self.folder = TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        root = Path(self.folder.name)
        self.segments = root / "voice"
        self.segments.mkdir()
        self.script = root / "script.json"
        self.scenes = [
            dict(id=1, narration="Every evening I tried to tell her something.", emotion="sad",
                 voice_direction="Soft and slow, quietly confessional", pause_after_ms=80),
            dict(id=2, narration="She walked away.", emotion="worried", pause_after_ms=100),
        ]
        self.script.write_text(json.dumps({"scenes": self.scenes}))
        self.enterContext(patch.multiple(v, BASE=root, OUTPUT=root, VOICE_DIR=self.segments,
            SCRIPT_FILE=self.script, API_KEY="fake-key", VOICE_ID="chosen", MODEL="s3-pro-free"))
        self.post = self.enterContext(patch.object(v.requests, "post"))
        self.enterContext(patch.object(v.time, "sleep"))
        self.local = self.enterContext(patch("local_voice.synthesize"))
        def mock_voice(lines, folder):
            for i in range(len(lines)):
                subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                    f"sine=frequency=750:duration={1+i*.2}", str(folder/f"{i}.wav")], check=True)
        self.local.side_effect = mock_voice

    def test_free_request_is_simplified_once_without_changing_voice(self):
        self.post.side_effect = [reply(400, "Failed to parse json request body fake-key"),
                                 reply(200, audio=self.clip), reply(200, audio=self.clip)]
        with redirect_stdout(StringIO()) as log:
            result = v.generate_voice()
        self.assertIn("request-format", log.getvalue())
        self.assertNotIn("fake-key", log.getvalue())
        self.assertNotIn("Every evening", log.getvalue())
        self.assertEqual(result["provider"], "fish_audio")
        calls = [c.kwargs for c in self.post.call_args_list]
        self.assertEqual(len(calls), 3)
        self.assertIn("prosody", calls[0]["json"])
        for call, scene in zip(calls[1:], self.scenes):
            self.assertEqual(call["json"], dict(reference_id="chosen", format="mp3", text=scene["narration"]))
        self.assertTrue(all(c["headers"]["model"] == "s3-pro-free" for c in calls))
        self.local.assert_not_called()

    def test_missing_voice_or_second_rejection_remakes_complete_track(self):
        for errors in ([reply(400, "Reference not found")], [reply(400), reply(422)]):
            with self.subTest(count=len(errors)):
                self.post.reset_mock()
                self.local.reset_mock()
                self.post.side_effect = [reply(200, audio=self.clip)] + errors
                result = v.generate_voice()
                self.assertEqual(result["provider"], "local")
                self.assertEqual(self.post.call_count, len(errors)+1)
                self.local.assert_called_once()
                self.assertEqual([x[0] for x in self.local.call_args.args[0]],
                                 [s["narration"] for s in self.scenes])
                a,b = result["segments"]
                self.assertAlmostEqual(a["end"], 1.08, places=2)
                self.assertEqual(a["end"], b["start"])
                self.assertEqual(b["end"], result["duration_seconds"])

    def test_transient_retry_and_ceiling(self):
        self.post.side_effect = [reply(429), v.requests.Timeout(), reply(200, audio=self.clip)]
        self.assertEqual(v.FishTrack().scene(self.scenes[0])["scene_id"], 1)
        for code in (503, 402, 401):
            self.post.reset_mock()
            self.post.side_effect = [reply(code)]*3
            with self.assertRaises(v.FishUnavailable):
                v.FishTrack().scene(self.scenes[0])
            self.assertEqual(self.post.call_count, 3 if code == 503 else 1)

    def test_policy_denial_is_not_retried(self):
        self.post.return_value = reply(400, "content policy")
        with self.assertRaisesRegex(RuntimeError, "denied"):
            v.generate_voice()
        self.post.assert_called_once()
        self.local.assert_not_called()

    def test_no_paid_or_unrecognized_model(self):
        for model in ("s3-pro","s3-pro-fre","drama-3",""):
            with patch.object(v,"MODEL",model), self.assertRaises(RuntimeError):
                v.generate_voice()
        self.post.assert_not_called()

    def test_scoped_resume_is_validated_without_buying_another_script(self):
        story = next(scripts.candidates())
        folder = Path(self.folder.name)
        (folder/"42.json").write_text(json.dumps(story))
        env = dict(GITHUB_RUN_ID="42", GITHUB_EVENT_NAME="schedule", GITHUB_RUN_ATTEMPT="2")
        for overrides in (dict(GITHUB_RUN_ID="43"), dict(GITHUB_RUN_ATTEMPT="1"),
                          dict(GITHUB_EVENT_NAME="workflow_dispatch"),dict(GITHUB_RUN_ID="../42")):
            self.assertIsNone(scripts.saved_draft(env | overrides, folder))
        with patch.dict(os.environ, env), patch.object(scripts, "SCRIPT_FILE", self.script), \
                patch.object(scripts, "load_history", return_value=[]) as history, \
                patch.object(scripts, "draft") as draft:
            result = scripts.generate_script(resume=scripts.saved_draft(env, folder))
            self.assertEqual(result["origin"], "recovered-draft")
            self.assertEqual(result["title"], story["title"])
            history.return_value = [story]
            with self.assertRaisesRegex(ValueError,"Duplicate"):
                scripts.generate_script(resume=scripts.saved_draft(env, folder))
            draft.assert_not_called()
