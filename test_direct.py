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
