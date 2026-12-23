"""Two original background plates for the Friday short. No external image calls."""
from pathlib import Path
import subprocess

HEADER = """<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 540 960">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0.1" y2="1">
<stop stop-color="#384f83"/><stop offset=".42" stop-color="#d3888a"/><stop offset=".72" stop-color="#ffbb80"/><stop offset="1" stop-color="#ffdc9f"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="1" y2="1">
<stop stop-color="#214261"/><stop offset=".7" stop-color="#5e9298"/><stop offset="1" stop-color="#387582"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
<stop stop-color="#bd7c64"/><stop offset="1" stop-color="#5f4054"/></linearGradient>
<radialGradient id="glow"><stop stop-color="#fff1ad" stop-opacity=".8"/><stop offset="1" stop-color="#ffaf5a" stop-opacity="0"/></radialGradient>
</defs>"""


def artwork(place):
    terrace = place == 'terrace'
    parts=[HEADER]
    def box(x,y,w,h,fill,r=0):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')
    def path(points,c):
        parts.append(f'<path d="{points}" fill="{c}"/>')
    def disc(x,y,r,c):
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
    box(0,0,540,650,'url(#sky)')
    disc(374,296,189,'url(#glow)')
    disc(374,296,43,'#fff0c2')
    for x,y in [(25,260),(291,164),(337,210),(394,328),(118,194)]:
        path(f'M{x} {y} q35 -6 54 -3 q23 -13 43 0 l72 4 q-98 6 -169 -1','#ffc898')
    for layer,color in enumerate(('#b87880','#73587a','#354967')):
        for j in range(12):
            x=49*j-layer*12
            y=370+layer*72+((j+4*layer)*71)%122
            box(x,y,51,641-y,color)
            box(x+13,y-10,27,15,color)
            for k in range(5):
                for m in range(3):
                    if (j+4*k+7*m)%5==2:
                        box(x+5+14*m,y+8+k*19,7,10,'#ffc37c')
    if terrace:
        box(0,566,540,84,'#925357')
        for i in range(4):
            for j in range(10):
                box(j*63-(i%2)*32,569+i*20,61,18,['#c87358','#bf6956','#ad6050'][(i+j)%3])
        box(0,558,540,12,'#fda16a')
        for x in (12,506):
            box(x,0,14,650,'#48384b')
        for i in range(10):
            x=i*60-26
            c=['#f6c153','#fff1bf'][i%2]
            box(x,0,60,95,c)
            disc(x+30,94,30,c)
        path('M0 111 Q220 324 540 111 L540 115 Q220 328 0 115','#493448')
        for i in range(1,9):
            a=i/9
            x=round(440*a+100*a*a)
            y=round(112+426*a*(1-a))
            disc(x,y+7,39,'url(#glow)')
            box(x-3,y,6,9,'#624655')
            disc(x,y+11,6,'#fff3b6')
    else:
        box(0,0,540,168,'url(#wall)')
        box(0,161,125,489,'url(#wall)')
        box(455,161,85,489,'url(#wall)')
        box(0,536,540,114,'url(#wall)')
        for x in (114,220,336,447):
            box(x,154,12,391,'#223249')
            box(x,154,3,391,'#93b3b0')
        for y in (154,241,538):
            box(106,y,358,12,'#242e44')
        box(97,551,377,9,'#f7b572')
        box(0,613,540,37,'#254157')
        box(9,248,90,195,'#925844',2)
        box(15,254,78,183,'#c99066')
        for j in range(8):
            x,y=20+j%2*34,263+j//2*41
            box(x,y,29,36,'#ffeecb')
            box(x+2,y+2,25,26,['#df7664','#549f98','#ffc74f','#48648a'][(j+1)%4])
            disc(x+16,y,3,'#313a51')
        box(454,450,80,194,'#354057')
        for y in range(461,629,41):
            box(457,y,73,38,'#ac6145')
            box(481,y+6,22,5,'#dda765')
        box(68,0,4,130,'#2a3347')
        disc(70,151,107,'url(#glow)')
        disc(70,161,15,'#fff5ce')
        path('M33 160 L55 118 H85 L107 160 Z','#f5a740')
    box(0,650,540,310,'url(#floor)')
    for i in range(-7,8):
        x=270+i*53
        path(f'M{x} 650 L{270+i*120} 960 h3 L{x+1} 650','#704653')
    for y in (654,678,713,758,817,896):
        box(0,y,540,2,'#714755')
    for x in (17,522):
        for j in range(16):
            z=x+((j*29)%117-56)
            y=448+((j*37)%142)
            path(f'M{x} 662 Q{z-34} {y+55} {z} {y} Q{z+25} {y+50} {x} 662',
                 ['#266564','#13555a','#5c9875','#34635d'][j%4])
        path(f'M{x-41} 630 h82 l-11 74 h-60 Z','#b8563c')
        box(x-45,626,90,15,'#f59263',3)
    return ''.join(parts)+'</svg>'


def draw(place,folder):
    if place not in ('studio','terrace'):
        raise ValueError('No matching art direction')
    base=Path(folder)/('friday-'+place)
    source=base.with_suffix('.svg')
    plate=base.with_suffix('.png')
    source.write_text(artwork(place))
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(source),'-frames:v','1',str(plate)],check=True)
    return plate
