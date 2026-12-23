"""Zero-network coverage of the actual actor renderer and all script actions."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from xml.etree import ElementTree
from direct import build
from generate_script import ALLOWED_ACTIONS


class Shots(unittest.TestCase):
    def test_all_actions(self):
        cast=[dict(character_id=name) for name in 'ABC']
        scenes=[]
        for i,action in enumerate(sorted(ALLOWED_ACTIONS)+['standing','working']):
            count=2 if action in ('holding hands','hugging','arguing','comforting') else 3 if i==13 else 1
            people=[dict(cast[j],scale=1.55,action=action,style='long_hair' if j==0 else 'short_hair',
                         facing=-1 if j==1 or i==14 else 1,expression='sad',end_expression='hopeful')
                    for j in range(count)]
            scenes.append(dict(id=i,location_id=str(i%3),characters=people,focus_character=0,
                               camera='wide shot',narration='"Tea & coffee?"',environment_motion='rain'))
        script=dict(title='Check',cast=cast,scenes=scenes)
        story=build(script,{i:{'start':i*3.3} for i in range(len(scenes))},1,len(scenes)*3.3)
        self.assertEqual(story['rooms'],3)
        self.assertEqual({s['contact'] for s in story['shots']},{'','holding hands','hugging'})
        self.assertTrue(any(s['second']=='screen' and s['message'] for s in story['shots']))
        self.assertEqual(story['frames'],len(scenes)*99)
        with tempfile.TemporaryDirectory() as d:
            Path(d,'story.json').write_text(json.dumps(dict(story,levels=[.73]*story['frames'])))
            code=Path('portrait.js').read_text()+'\n'+Path('lens.js').read_text()+chr(10)+Path('drama.js').read_text()
            Path(d,'play.cjs').write_text(code.replace('num++){','num+=11){'))
            lines=subprocess.check_output(['node','play.cjs','0',str(story['frames'])],cwd=d,text=True).splitlines()
            self.assertEqual(len(lines),9*len(scenes))
            last=''
            for line in lines:
                idx,board,z,x,y,soft,blur,svg=line.split(' ',7)
                self.assertEqual(int(board)%3,int(idx)//99%3)
                self.assertEqual(int(soft),int(board)+3)
                self.assertGreaterEqual(float(z)*270-abs(float(x)),270)
                self.assertGreaterEqual(float(z)*480-abs(float(y)),480)
                self.assertTrue(0<=float(blur)<=1)
                self.assertNotEqual(svg,last)
                self.assertNotIn('Infinity',svg)
                ElementTree.fromstring(svg)
                last=svg

    def test_camera_plan_and_depth(self):
        from generate_script import ALLOWED_CAMERAS
        cast=[dict(character_id='A')]
        people=[dict(cast[0],scale=1.6,style='long_hair',action='standing',
                     facing=1,expression='neutral',end_expression='sad')]
        cameras=sorted(ALLOWED_CAMERAS)
        scenes=[dict(id=i,location_id='room',characters=people,focus_character=0,
                     narration="It wasn't her turn.",camera=cam)
                for i,cam in enumerate(cameras)]
        story=build(dict(title='Focus',cast=cast,scenes=scenes),
                    {i:{'start':i*2} for i in range(len(scenes))},1,len(scenes)*2)
        self.assertEqual(cameras,[s['camera'] for s in story['shots']])
        story['levels']=[0]*story['frames']
        with tempfile.TemporaryDirectory() as directory:
            dest=Path(directory)
            (dest/'story.json').write_text(json.dumps(story))
            code='\n'.join(Path(name+'.js').read_text() for name in ('portrait','lens','drama'))
            (dest/'play.cjs').write_text(code)
            def pose(cam,f):
                start=cameras.index(cam)*60+f
                raw=subprocess.check_output(['node','play.cjs',str(start),str(start+1)],cwd=dest,text=True)
                return list(map(float,raw.split(' ',7)[2:5]))
            self.assertEqual(pose('static shot',1),pose('static shot',58))
            self.assertLess(pose('slow zoom in',1)[0],pose('slow zoom in',58)[0])
            self.assertGreater(pose('slow zoom out',1)[0],pose('slow zoom out',58)[0])
            self.assertNotEqual(pose('vertical pan',1)[2],pose('vertical pan',58)[2])


class Wardrobe(unittest.TestCase):
    def test_costume_stays_with_actor_and_not_shot_order(self):
        # Check both hair styles and all six coat colors using the real SVG renderer.
        cast = [dict(character_id=name) for name in 'AB']
        people = [dict(actor, scale=1.55, style=hair, action='standing', facing=1,
                       expression='neutral', end_expression='sad')
                  for actor, hair in zip(cast, ('long_hair', 'short_hair'))]
        order = [0, 1, 0]
        scenes = [dict(id=i, location_id='room', characters=[people[j]], focus_character=0,
                       camera='face close up', narration='She paused.')
                  for i, j in enumerate(order)]
        story = build(dict(title='Wardrobe', cast=cast, scenes=scenes),
                      {i: {'start': i*2} for i in range(3)}, 1, 6)
        story['levels'] = [0]*story['frames']
        colors = {'#30394f', '#56374a', '#314b51', '#594354', '#3f4e65', '#45405a'}
        seen = set()
        with tempfile.TemporaryDirectory() as directory:
            dest = Path(directory)
            code = chr(10).join(Path(name+'.js').read_text() for name in ('portrait','lens','drama'))
            (dest/'play.cjs').write_text(code.replace('num++){', 'num+=60){'))
            for seed in range(6):
                story['seed'] = seed
                (dest/'story.json').write_text(json.dumps(story))
                raw = subprocess.check_output(['node','play.cjs','12','180'],cwd=dest,text=True)
                outfits = []
                for frame in raw.splitlines():
                    svg = ElementTree.fromstring(frame.split(' ',7)[7])
                    fills = [el.get('fill') for el in svg.iter()]
                    self.assertEqual(fills.count('#e4364b'), 1)
                    coat = set(fills) & colors
                    self.assertEqual(len(coat), 1)
                    seen.update(coat)
                    outfits.append(coat)
                self.assertEqual(len(outfits), 3)
                self.assertEqual(outfits[0], outfits[2])
                self.assertNotEqual(outfits[0], outfits[1])
        self.assertEqual(seen, colors)


class AudioClock(unittest.TestCase):
    def test_all_speech_samples_retained_in_last_frame(self):
        import wave
        import math
        import numpy as np
        import direct
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp, patch.object(direct,'OUT',Path(temp)):
            for n in (48000,48001,47999,1757108):
                frames=math.ceil(n/1600)
                voice=Path(temp)/'source.wav'
                samples=np.zeros(n,dtype='<i2')
                samples[-1]=12000
                with wave.open(str(voice),'wb') as f:
                    f.setparams((1,2,48000,0,'NONE',''))
                    f.writeframes(samples.tobytes())
                direct.music({'shots':[]},n/48000,'warm_hopeful')
                mix=direct.soundtrack(voice,frames)
                with wave.open(str(mix),'rb') as f:
                    self.assertEqual(f.getnframes(),frames*1600)
                    self.assertEqual(f.getframerate(),48000)
                    out=np.frombuffer(f.readframes(f.getnframes()),'<i2')
                    self.assertGreater(out[n-1],11000)
                with self.assertRaises(ValueError):
                    direct.soundtrack(voice,frames+2)
