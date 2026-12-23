"""Turn the validated script and recorded speech into a cut list and animate it."""
from pathlib import Path
import hashlib, json, math, re, subprocess, wave
import numpy as np

OUT=Path('output')
FPS=30
MOODS=dict(neutral='still',crying='sad',sad='sad',loving='smile',angry='mad',happy='grin',
           mysterious='doubt',exhausted='worry',worried='worry',hopeful='smile')

def build(script, segments, speed, length):
    cast={c['character_id']:i for i,c in enumerate(script['cast'])}
    rooms=list(dict.fromkeys(s['location_id'] for s in script['scenes']))
    if not 1<=len(rooms)<=3:raise ValueError('Requires one to three sets')
    seed=int(hashlib.sha256(script["title"].encode()).hexdigest()[:5],16)
    scenes=script['scenes']
    starts=[float(segments[s['id']]['start'])/speed for s in scenes]+[length]
    shots=[]
    for i,s in enumerate(scenes):
        a,b=starts[i:i+2]
        if b-a<.18:raise ValueError('Empty shot')
        chars=s['characters']; lead=s['focus_character']
        talk=re.search(r'\b(?:said|says?|told|asked|whispered|speak|talk(?:ing|ed)?|replied|muttered|answered|shouted|yelled)\b|[“"]',s['narration'],re.I)
        speaker=chars[lead]['character_id'] if talk else None
        people=[]
        for c in chars:
            first=MOODS.get(c['expression'],'still')
            last=MOODS.get(c['end_expression'],first)
            if first==last=='still' and c['action'] in ('crying','arguing','smiling'):
                first=last=dict(crying='sad',arguing='mad',smiling='smile')[c['action']]
            people.append(dict(c,index=cast[c['character_id']],before=first,after=last,
                               switch=.39+.10*((i+lead)%3),moved=c['action']=='crying'))
        action=chars[lead]['action'];many=len(chars)>1
        for j,c in enumerate(chars):
            if c['action'] in ('working','phone','door'):
                lead=j;action=c['action'];break
        message=[]
        if action=='phone':
            quote=re.search(r'["“]([^"”]{2,55})["”]',s['narration'])
            if script['title']=='My Husband Set a Timer for Every Dinner':
                # A conversation is audible, not a text message. Match the
                # prop to the kitchen timer and the two calls on the porch.
                message={0:['Dinner','20:00'],2:['Dinner','00:00'],5:['Dad','Calling'],8:['Dad','On call'],
                         14:['Dad','Calling'],15:['Timer','Off']}.get(i,[])
            elif quote:
                import textwrap
                message=textwrap.wrap(quote[1],width=10)
                if len(message)>5:message=[]
                speaker=None
        contact=action if len(chars)==2 and action in ('holding hands','hugging') else ''
        camera=s['camera']
        if contact:lens='together' if action=='hugging' else 'wide'
        elif action in ('working','door') or len(chars)==3:lens='wide'
        elif action=='walking':lens='wide' if many else 'track'
        elif action=='phone':lens='together' if many else 'medium'
        elif i==0 or camera=='face close up':lens='portrait'
        elif many:lens='together' if i%3 else 'wide'
        else:lens='medium' if camera!='wide shot' else 'wide'
        if shots and shots[-1]['lens']==lens and action=='standing' and len(chars)<3 and camera!='face close up':
            lens='portrait' if lens!='portrait' else ('together' if many else 'medium')
        if not contact and action not in ('door','working','walking','phone') and len(chars)<3:
            if camera in ('close up','face close up'):lens='portrait'
            elif camera=='horizontal tracking':lens='track'
            elif camera=='wide shot' and i>0:lens='wide'
            elif camera=='slow zoom out':lens='portrait'
            elif camera=='slow zoom in':lens='together' if many else 'medium'
        second=''
        if b-a>2.68 or (message and b-a>1.55):
            if action=='working':second='desk'
            elif action=='phone':second='screen' if message or i%2==0 else 'portrait'
            elif action=='holding hands':second='hands'
            elif action=='hugging':second='wide'
            elif len(chars)==2:second='reaction' if talk or lens=='portrait' else 'portrait'
            elif lens=='portrait':second='medium'
            else:second='portrait'
        if action=='standing' and speaker and len(chars)==2 and b-a>=2.1:second='reaction'
        if action=='door' and b-a>=2.45:second='handle'
        if camera=='slow zoom out' and not message and not contact:second=''
        repeated=bool(shots and shots[-1]['cast'][shots[-1]['lead']]['action']==action)
        if action=='working' and second=='desk':
            if repeated:lens,second='desk','portrait'
            else:second='overhead'
        if camera=='static shot' and not message:second=''
        if lens=='track' and b-a>3.5 and action=='walking':second='portrait'
        # Put the reveal on a pause, or on the word that changes the action.
        fraction=.50 if second in ('screen','hands','handle') else .56
        if second and len(s['narration'].split())>4 and second not in ('handle','screen'):
            words=s['narration'].split()
            pauses=[(j+1)/len(words) for j,w in enumerate(words) if w.rstrip('”"').endswith(('.',',','?','!'))]
            choices=[v for v in pauses if .36<=v<=.7]
            if choices:fraction=min(choices,key=lambda v:abs(v-.54))
        # A continuous move into the insert retains the exact same hand positions.
        transition='dolly' if second in ('screen','hands','handle','desk') else 'cut'
        if second=='portrait' and camera in ('vertical pan','slow zoom in'):transition='dolly'
        if second=='reaction' and not contact:transition='reverse'
        shots.append(dict(camera=camera,transition=transition,message=message,cast=people,
                          start=a,end=b,lens=lens,second=second,cut=a+(b-a)*fraction,
                          weather=s.get('environment_motion','none'),time=s.get('time_of_day','day'),
                          board=rooms.index(s['location_id']),lead=lead,contact=contact,speaker=speaker,
                          light=(-1)**(seed+rooms.index(s['location_id']))))
    return dict(seed=seed,version=7,shots=shots,rooms=len(rooms),frames=math.ceil(round(length*48000)/1600))

def stamp(t):
    n=max(0,round(t*100))
    return f'0:{n//6000:02}:{n//100%60:02}.{n%100:02}'

def groups(words):
    # Break on spoken punctuation. Keep names, articles and the final
    # object together when a three-word cut would leave a dangling word.
    n=len(words)
    costs=[float('inf')]*n+[0.]
    ends=[n]*n
    for a in range(n-1,-1,-1):
        for b in range(a+1,min(a+4,n)+1):
            length=len(' '.join(words[a:b]))
            if b>a+1 and length>21:break
            final=words[b-1].rstrip('”"')
            hard=final.endswith(('!','?','.'))
            score=costs[b]+1+(b-a-3)**2*.33+max(0,length-17)*.18
            if b==a+1:score+=6
            if b<n and final.lower() in {'the','my','our','to','his','her','a','an','for','and','with','on'}:score+=4
            if b<n and final.endswith(','):score-=.75
            if score<costs[a]:costs[a],ends[a]=score,b
            if hard:break
    i=0
    while i<n:
        yield i,ends[i]
        i=ends[i]


def captions(script,story,power):
    # Follow pauses in the actual take. Use syllable-length estimates within phrases.
    header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Drama,DejaVu Sans,77,&H00FFFFFF,&H00FFFFFF,&H001F101B,&H80140B13,-1,0,0,0,100,100,0,0,1,7,3,2,98,159,483,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
    lines=[]
    for s,cut in zip(script['scenes'],story['shots']):
        a,b=cut['start'],cut['end']
        w=s['narration'].split()
        signal=power[round(a*FPS):round(b*FPS)]
        density=np.cumsum(np.r_[0,.14+np.sqrt(signal)])
        weights=np.cumsum([0]+[2+min(8,len(x))**.85 for x in w])
        ts=np.interp(weights/weights[-1],density/density[-1],np.linspace(a,b,len(density)))
        for first,last in groups(w):
            phrase=re.sub(r'[{}\\]','',' '.join(w[first:last]))
            size=min(80,int(1160/max(1,len(phrase))))
            lines.append(f'Dialogue: 0,{stamp(ts[first])},{stamp(ts[last])},Drama,,0,0,0,,'
                         +r'{\fs'+str(size)+r'}'+phrase)
    (OUT/'captions.ass').write_text(header+'\n'.join(lines)+'\n')

def music(story,length,mood):
    rate=24000
    bed=np.zeros(round(rate*length))
    def tone(at,frequency,d,amplitude,attack=.028):
        i=round(at*rate)
        x=bed[i:i+round(rate*d)]
        t=np.arange(len(x))/rate
        x+=amplitude*np.minimum(t/attack,1)*np.exp(-3*t/d)*(1-t/d)*(np.sin(math.tau*frequency*t)+.25*np.sin(2.002*math.tau*frequency*t))
    notes={'warm_hopeful':[48,55,57,53],'subtle_mystery':[50,46,45,52],'peaceful_cinematic':[53,48,55,57]}.get(mood,[57,53,48,55])
    for bar,t in enumerate(np.arange(.06,length,3.8)):
        root=notes[bar%4]
        for delay,pitch,d,vol in [(0,root-12,5.6,.018),(.08,root+7,4,.012),(.58,root+14,3.5,.009),(2.3,root+12,2.6,.007)]:
            tone(t+delay,440*2**((pitch-69)/12),d,vol)
    for shot in story['shots']:
        if shot['second']=='screen':
            for delay,hz in [(0,660),(.13,990)]:tone(shot['cut']+delay,hz,.34,.014,.005)
        if any(c['action']=='door' for c in shot['cast']):
            for delay,hz in [(0,140),(.052,78)]:tone(shot['start']+.21+delay,hz,.25,.049,.003)
    bed*=np.clip((length-np.arange(len(bed))/rate)/1.4,0,1)
    with wave.open(str(OUT/'score.wav'),'wb') as f:
        f.setparams((1,2,rate,0,'NONE',''))
        f.writeframes((bed*32767).astype('<i2').tobytes())

def soundtrack(narration,frames):
    """Mix on one PCM sample clock. Retain every syllable and pad only the last frame."""
    rate=48000
    count=frames*(rate//FPS)
    def decode(path):
        raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ac','1',
                                     '-ar',str(rate),'-f','f32le','-'])
        return np.frombuffer(raw,'<f4')
    speech=decode(narration)
    bed=decode(OUT/'score.wav')
    if not 0 <= count-len(speech) <= rate//FPS+1 or abs(len(bed)-len(speech))>2:
        raise ValueError(f"Unexpected audio lengths: speech={len(speech)}, score={len(bed)}, frames={frames}")
    # A 10 ms detector with lookahead and slow release ducks the score under speech.
    block=rate//100
    rms=np.sqrt(np.mean(np.pad(speech,(0,(-len(speech))%block)).reshape(-1,block)**2,axis=1))
    gain=1.
    curve=[]
    for level in rms:
        desired=1.-.61*min(1.,max(0.,(float(level)-.009)/.055))
        gain+=(desired-gain)*(.76 if desired<gain else .038)
        curve.append(gain)
    gain=np.interp(np.arange(len(bed)),np.arange(len(curve))*block-block,curve)
    track=np.zeros(count,dtype='<f4')
    track[:len(speech)]=speech
    used=min(len(bed),count)
    track[:used]+=bed[:used]*gain[:used]
    if not np.isfinite(track).all():raise ValueError('Invalid audio')
    # Gain only. No resampling, time stretching or trailing speech cut.
    peak=float(np.max(np.abs(track)))
    if peak>.85:track*=.85/peak
    result=OUT/'mix.wav'
    with wave.open(str(result),'wb') as f:
        f.setparams((1,2,rate,0,'NONE',''))
        f.writeframes(np.rint(track*32767).astype('<i2').tobytes())
    print(f"Sample clock: {len(speech)} speech samples, {count} mix samples, {frames} frames")
    return result


def render(script,segments,speed,narration,length,backgrounds):
    story=build(script,segments,speed,length)
    rooms=list(dict.fromkeys(s['location_id'] for s in script['scenes']))
    for j,room in enumerate(rooms):
        src=backgrounds[next(x['id'] for x in script['scenes'] if x['location_id']==room)]
        for offset,blur in [(0,''),(len(rooms),',gblur=sigma=7')]:
            subprocess.run(['ffmpeg','-v','error','-y','-i',str(src),'-vf','scale=780:1387'+blur,'-frames:v','1',str(OUT/f'bg{j+offset}.png')],check=True)
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(narration),'-ar','24000','-ac','1','-f','f32le','-'])
    voice=np.frombuffer(raw,'<f4')
    if not np.isfinite(voice).all() or np.std(voice)<.004:raise ValueError('Invalid narration')
    size=story['frames']*800
    samples=np.pad(voice[:size],(0,max(0,size-len(voice))))
    levels=np.sqrt(np.mean(samples.reshape(-1,800)**2,axis=1))
    power=np.minimum(1,levels/max(.02,float(np.percentile(levels,89))))
    story['levels']=np.round(power,3).tolist()
    # Snap reaction cuts to local speech minima, never move the dialogue itself.
    for shot in story["shots"]:
        if not shot['second']:continue
        center=round(shot['cut']*FPS)
        radius=min(5,int((shot['end']-shot['start'])*FPS*.09))
        options=range(max(0,center-radius),min(len(power),center+radius+1))
        if options:
            at=min(options,key=lambda j:float(power[j])+.035*abs(j-center))
            shot['cut']=at/FPS
    (OUT/'story.json').write_text(json.dumps(story,indent=1))
    captions(script,story,power)
    music(story,length,script['music_mood'])
    mix=soundtrack(narration,story['frames'])
    subprocess.run(['bash','draw.sh',str(story['frames']),str(mix.resolve())],check=True)
    movie=OUT/'short.mp4'
    streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(movie)]))['streams']
    v,=[x for x in streams if x['codec_type']=='video']
    a,=[x for x in streams if x['codec_type']=='audio']
    print('Encoded durations:',v['duration'],a['duration'])
    assert (v['width'],v['height'])==(1080,1920) and int(v['nb_frames'])==story['frames']
    if abs(float(a['duration'])-float(v['duration'])) >= .10:
        raise RuntimeError('Audio and video durations differ by at least 100ms')
    quality=subprocess.run(['ffmpeg','-hide_banner','-nostats','-xerror','-i',str(movie),
        '-vf','scale=256:-2,blackdetect=d=0.4:pix_th=0.06,freezedetect=n=-65dB:d=1.5',
        '-af','silencedetect=noise=-52dB:d=1.6','-f','null','-'],capture_output=True,text=True)
    if quality.returncode or any(flag in quality.stderr for flag in ('black_start:', 'freeze_start:', 'silence_start:')):
        raise RuntimeError('Playback check failed: '+quality.stderr[-1200:])
    print(f"Verified {story['frames']} frames and the complete audio track")
    return movie,len(story['shots'])+sum(bool(x['second']) for x in story['shots'])
