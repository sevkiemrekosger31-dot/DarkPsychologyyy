"""Offline checks for the story-to-background mapping. No API calls."""
import base64
import io
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from PIL import Image

import generate_short as video
from animation_engine import grade_background
from generate_script import validate_script


def story(ids):
    scenes = []
    for i, key in enumerate(ids):
        scenes.append({
            "location_id": key,
            "background": "A room with wood floors",
            "camera": "slow zoom in" if i == 0 else "wide shot",
            "narration": "She finally told him the truth.",
            "emotion": "hopeful",
            "expression": "happy",
            "character_action": "phone" if i == 3 else "standing",
            "voice_direction": "quiet",
            "environment_motion": "none",
            "characters": [{"character_id": "A"}],
        })
    return validate_script({
        "title": "The letter", "topic": "Trust", "category": "family",
        "description": "A family story", "cast": [{"character_id": "A"}],
        "scenes": scenes,
    })


def image_result():
    buf = io.BytesIO()
    Image.new("RGB", (32, 48), (160, 150, 120)).save(buf, format="PNG")
    return SimpleNamespace(data=[SimpleNamespace(
        b64_json=base64.b64encode(buf.getvalue()).decode()
    )])


class LocationTests(unittest.TestCase):
    def test_return_to_room_reuses_asset_across_time_and_camera(self):
        script = story(["Living Room", "living-room_evening", "kitchen_day",
                        "living_room_night_wide"] + ["living_room"] * 12)
        locations = video.build_location_map(script)
        self.assertEqual(set(locations), {"living_room", "kitchen"})
        self.assertEqual(script["visual_count"], 2)
        self.assertEqual(locations["living_room"]["times"], {"day", "evening", "night"})
        self.assertIn("phone", locations["living_room"]["props"])
        self.assertEqual(script["scenes"][0]["camera"], "slow zoom in")
        with tempfile.TemporaryDirectory() as folder, patch.object(
            video, "BACKGROUNDS", Path(folder)
        ), patch.object(video, "get_client") as client:
            generate = client.return_value.images.generate
            generate.return_value = image_result()
            paths = video.prepare_backgrounds(script, locations)
            self.assertEqual(len(paths), 16)
            self.assertEqual(paths[1], paths[2])
            self.assertEqual(paths[1], paths[4])
            self.assertNotEqual(paths[1], paths[3])
            self.assertEqual(generate.call_count, 2)
            self.assertIn("phone", generate.call_args_list[0].kwargs["prompt"])
            self.assertEqual(video.prepare_backgrounds(script, locations), paths)
            self.assertEqual(generate.call_count, 2)

    def test_no_quota_or_merging_similar_spaces(self):
        ids = ["home_kitchen", "moms_kitchen", "night_market", "office",
               "garden", "hallway", "street"] + ["office_day"] * 8
        self.assertEqual(story(ids)["location_count"], 7)
        self.assertEqual(story(["bedroom"] * 18)["location_count"], 1)
        self.assertEqual(story([f"room_{i}" for i in range(15)])["location_count"], 15)

    def test_lighting_preserves_source(self):
        original = Image.new("RGB", (12, 24), (160, 150, 120))
        night = grade_background(original, "night")
        self.assertEqual(night.size, original.size)
        self.assertNotEqual(night.tobytes(), original.tobytes())
        self.assertEqual(original.getpixel((0, 0)), (160, 150, 120))


if __name__ == "__main__":
    unittest.main()


class StageTests(unittest.TestCase):
    def test_eyelines_and_contact_geometry(self):
        """Run the actual stage code without rendering media or using APIs."""
        import json
        import subprocess
        root = Path(__file__).resolve().parent
        people = [dict(character_id=who, facing=side, scale=scale, action='standing')
                  for who, side, scale in [('A', 1, 1.55), ('B', -1, 1.7)]]
        shots = [dict(board=0, cast=pair, lead=0) for pair in (people,people[::-1])]
        for action in ('hugging','holding hands'):
            shots.append(dict(board=0,cast=[dict(c,action=action) for c in people],
                              lead=0,contact=action))
        js = chr(10).join((root / name).read_text() for name in
                          ('portrait.js','lens.js','drama.js'))
        js += """
const reaction=shots[1];
if(reaction.cast[reaction.lead].character_id!=='B'||reaction.cast[0].character_id!=='A'
   ||reaction.cast[1].facing!==-1)throw Error('Lost the speaker or eyeline');
for(const shot of shots.slice(2)){
 let previous=Infinity;
 for(let frame=0;frame<=30;frame++){
   u=frame/30;
   const [left,right]=blocking(shot);
   const distance=right.x-left.x;
   if(distance<66*(left.z+right.z)||distance>previous+.00001)throw Error('Faces overlap or reverse');
   previous=distance
 }
 if(previous>235)throw Error('People never came together')
}
"""
        with tempfile.TemporaryDirectory() as folder:
            Path(folder,'story.json').write_text(json.dumps(dict(seed=0,shots=shots,levels=[])))
            Path(folder,'stage.cjs').write_text(js)
            subprocess.run(['node','stage.cjs','0','0'],cwd=folder,check=True)
