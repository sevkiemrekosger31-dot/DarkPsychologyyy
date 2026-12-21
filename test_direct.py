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
            code=Path('portrait.js').read_text()+'\n'+Path('drama.js').read_text()
            Path(d,'play.cjs').write_text(code.replace('num++){','num+=11){'))
            lines=subprocess.check_output(['node','play.cjs','0',str(story['frames'])],cwd=d,text=True).splitlines()
            self.assertEqual(len(lines),9*len(scenes))
            last=''
            for line in lines:
                idx,board,z,x,y,svg=line.split(' ',5)
                self.assertEqual(int(board)%3,int(idx)//99%3)
                self.assertNotEqual(svg,last)
                self.assertNotIn('Infinity',svg)
                ElementTree.fromstring(svg)
                last=svg
