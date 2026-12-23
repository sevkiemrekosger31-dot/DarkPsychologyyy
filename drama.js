// World units are 540 x 960. All motion and cuts use the narration clock.
// Use the same coat for a character in front and reverse shots.
const palette=['#30394f','#56374a','#314b51','#594354','#3f4e65','#45405a'];
function neckline(role){
 const accent='#e4364b';
 // One character keeps the same neckline across the whole episode.
 if(n%4>=2){
  p('M-32 62Q0 77 32 62L24 74L0 87L-24 74Z',accent,ink,2.3);
  p('M-24 59Q0 65 24 59L0 78Z','#e6e4df',ink,1.7);
  p('M-33 137Q0 145 33 137','','#ffffff36',1.7);
  return
 }
 p('M-26 59L26 59L0 105Z','#eee8dc',ink,2);
 p('M-37 59L-20 59L0 105L-27 84L-22 78L-33 76Z','#ffffff24',ink,2);
 p('M37 59L20 59L0 105L27 84L22 78L33 76Z','#00001536',ink,2);
 line(0,106,0,149,ink,1.7);
 for(let y of [117,133])o(-5,y,1.8,1.8,iv);
 if(role==='woman'){
  p('M-18 64Q-1 70 18 64L9 78L-2 85L-12 78Z',accent,ink,1.8);
  p('M-1 83L10 74L3 95Z','#a01f3c',ink,1.4);
  line(-10,70,0,74,'#ff9c9a',1.5);
 }else{
  p('M-10 65H10L5 76L8 89L0 103L-8 89L-5 76Z',accent,ink,1.9);
  line(-5,76,5,76,'#8a1a32',2);
 }
}
function chair(x,y,z){
 G(x,y,z);
 for(let a of [-1,1])line(36*a,177,42*a,249,'#552d32',10);
 r(-53,48,106,114,17,'@desk',ink,3);r(-46,55,92,88,14,'#8c4441',ink,2);
 r(-56,146,112,26,9,'@cup',ink,4);end()
}
function screen(x,y,z,angle,open,message){
 G(x,y,z,angle);
 r(-34,-61,68,122,10,'#282338',ink,3);r(-30,-56,60,111,8,'#dff4ee');r(-9,-54,18,4,2,ink);
 if(message.length){
   r(-26,-36,52,12+message.length*10,5,sea);
   for(let j=0;j<message.length;j++)label(message[j],0,-25+j*10,8,white,47)
 }else for(let j=0;j<3;j++){
   let dir=j===1?1:-1;
   G(dir*4,-30+j*26,1,0,1,j===2?open:1);r(-20,-8,40,17,6,dir>0?sea:'#c0cae2');
   for(let i=0;i<3;i++)o(-9+9*i,1-1.6*sin(7*t+i),2,2,white);
   end()
 }
 r(-9,48,18,2,1,ink);end()
}
function door(x,y,z,side){
 G(x,y,z*side,0,z);
 r(-11,-44,170,303,4,'@desk',ink,3);r(-4,-37,156,293,1,'#313248');
 r(5,-28,134,285,1,'#ffdf9b');let w=133*(1-.76*E(.06,.83,u));
 p('M4 254L138 254L218 328L-90 328Z','#ffdc9134','');
 G(138-w,-29,w/133,0,1);
 r(0,0,133,284,1,'@desk',ink,4);
 for(let j=0;j<2;j++)r(12,13+136*j,108,116,4,j?'#99563b':'#a35938','#612d2a',4);
 o(15,143,9,9,'@brass',ink,3);end();end()
}
function identity(c){
 return story.seed+[0,3,5][c.index%3]+Math.floor(c.index/3)
}
function arm(side,x,y){
 reachArm(side*32,77,x,y,y<74?-side:side)
}
function grip(c){
 const beat=E(.12,.74,u);
 return [c.facing*(58+6*beat),122-39*beat+sin(3.5*t+1.3*c.index)]
}
function hinge(){
 return 138-118*(1-.76*E(.06,.83,u))
}
function actor(body,shot,frame){
 let {c,x,y,z,side,j}=body;
 n=identity(c);
 const role=c.style==='long_hair'?'woman':'man',a=c.action;
 const phase=3.5*t+1.3*c.index,breath=sin(phase),beat=E(.12,.74,u);
 const m=u>c.switch?c.after:c.before;
 const down=(a==='lowering the head'||a==='crying'?beat:m==='worry'?.4:0);
 const talking=shot.speaker===c.character_id?(levels[frame]||0):0;
 const seated=['working','sitting'].includes(a);
 const pace=a==='walking'?1:['door','hugging'].includes(a)?1-E(.4,.75,u):0;
 const stride=cos(body.walk*PI/49)*pace;
 const rise=breath*1.6-abs(stride)*6+down*3;
 const top=palette[n%palette.length];
 if(seated)chair(x,y,z);
 G(x,y,z);
 o(0,254,65,9,'#291c3642');o(0,254,48,5,'#1f182542');
 for(let sign of [-1,1])gait(sign,body.walk,1,side,rise,pace>0,seated);
 const lean=['working','door'].includes(a)?0:side*((a==='walking'?3.2:down*4)+1.1*breath+2.2*sin(PI*beat));
 G(0,143+rise,1,lean);
 G(0,-143);
 if(role==='woman'){
  let h=haircolor(role);
  p('M-62 -8Q-76 33 -66 77Q-30 100 2 88Q53 103 68 68L61 -12Z',h,ink,3)
 }
 // Tailored clothing and cuffs identify a character across all sets.
 p('M-36 71Q-30 47 0 48Q36 49 37 73L33 149Q0 158 -34 149Z',top,ink,3.4);
 coatLight();
 neckline(role);
 let far=[-side*(47+3*breath),146+breath],near=[side*(47+5*breath),144-2*breath];
 if(a==='walking'){
   near=[side*(49-31*stride),150-19*abs(stride)];
   far=[-side*(49-31*stride),151-17*abs(stride)]
 }
 if(a==='arguing'){near=[side*(68+19*beat),92-49*beat+10*sin(phase*1.6)];far=[-side*43,108+breath*7]}
 if(a==='lowering the head'){near=[side*(43-31*beat),137-46*beat];far=[-side*(44-39*beat),139-29*beat]}
 if(a==='sitting'){near=[side*43,152];far=[-side*16,147]}
 if(a==='working'){near=[side*(45+14*sin(t*7)),121+3*cos(t*13)];far=[-side*8,121]}
 if(a==='phone'){near=grip(c);far=[side*(14+20*beat),127-30*beat]}
 if(a==='door'){
  near=[side*(body.doorOffset+hinge()),114-rise];
  far=[-side*(49+11*stride),140-8*beat]
 }
 if(a==='comforting'||a==='smiling'||shot.speaker===c.character_id&&a==='standing'){
  near=[side*(51+22*beat),140-46*beat+7*breath]
 }
 if(shot.contact){near=[side*(47+42*beat),140-32*beat];if(a==='hugging')far=[side*12,96]}
 if(a==='crying'){far=[-side*40,119-37*beat];near=[side*(42-19*beat),124-95*beat]}
 arm(-side,...far);
 const tilt=side*(sin(phase)*1.6+12*down+(a==='phone'?8:0)+(m==='shock'?-6*(1-beat):0));
 const blink=((t+.81*c.index+.37)%3.23)<.11||
    (c.before!==c.after&&abs(u-c.switch)<.028);
 glance=a==='phone'||a==='working'?.72*beat:down*.58;
 G(side*down*8,down*7);
 face(role,m,side,phase,talking,tilt,blink,side*(1-.67*down-.4*glance)+.24*sin(1.8*t));
 if(a==='crying'||m==='sad'&&c.moved){
  for(let r of [-1,1]){let e=(t*.71+r*.21)%1;if(e<0)continue;
    G(r*22+side*9,13+e*32,1,0,1,1-e);p('M0 -5Q8 5 0 6Q-8 4 0 -5','#83d2ed','#397092',1);end()}
 }
 end();
 glance=0;
 if(!shot.contact)arm(side,...near);
 if(a==='door'){
  o(near[0],near[1],6.4,6.4,'@brass',ink,1.8);
  o(near[0]-side*4,near[1]+2,4.6,4.6,ink)
 }
 if(a==='arguing')beatMark(near[0]+side*3,near[1],side,(u-.44)*3,.83);
 if(a==='phone'&&shot.message.length){
  const ring=E(.01,.18,u)*(1-E(.18,.46,u));
  glow(near[0],near[1]-13,75,.33*ring);
  beatMark(near[0]+side*20,near[1]-33,side,(u-.04)*3.5,.56);
 }
 if(a==='phone'){screen(near[0],near[1]-13,.52,side*6,beat,shot.message);o(near[0]-side*15,near[1],5,6,'@skin',ink,2)}
 if(a==='working'){
  G(0,-rise,side,0,1);r(-45,123,162,12,3,'@scroll',ink,3);for(let e of [-31,101])r(e,135,8,114,1,'@desk',ink,2);
  r(6,114,64,9,2,iv,ink,1.8);line(side*near[0]-5,119,side*near[0]+8,92,gold,4);o(side*near[0],109,6,6,'@skin',ink,2);end()
 }
 end();end();end()
}
function layer(shot,front,pan){
 const rain=shot.weather==='rain',night=shot.time==='night';
 if(!front){
  if(night)r(0,0,540,960,0,'#16265941');
  if(shot.time==='evening')r(0,0,540,960,0,'#a946170b');
  glow((shot.light>0?462:62)+pan,158+18*sin(t*.61),306,.16+.045*cos(t*.99));
  if(rain)for(let i=1;i<=89;i++){
   let x=(i*47+888-t*86%600)%600-40,y=(i*829+t*(530+i%8*47))%990-16;
   line(x,y,x-3,y+18,'#cfefff6b',1.35)
  }
 }else{
   r(0,0,540,960,0,'@vignette');
   for(let i=1;i<=(shot.weather==='none'?0:shot.weather==='light particles'?38:19);i++){
    const near=i%6===1;
    let X=((i*317+sin(t*.61+i)*14+pan*(near?2.2:.7)+720)%660)-54,Y=(i*133+5800-t*(4+i%7))%1000-22;
    if(near){if(X<64||X>467)glow(X,Y,26,.24)}
    else{G(X,Y,1,0,1,.26+.19*sin(2*t+i*4));o(0,0,1.9,1.9,'#fffac9');end()}
   }
 }
}
// Stage everything in world space before selecting the lens. Hands and props
// move with their owners, even through a continuous cut-in or reverse angle.
// Keep both people on their established side of the conversation. The writer
// may list the speaker first in each angle. Preserve that actor as the lead.
function keepEyelines(sequence){
 const leftByPair=new Map();
 for(const shot of sequence){
   if(shot.cast.length!==2||shot.cast.some(c=>c.action==='walking'))continue;
   const key=JSON.stringify([shot.board,shot.cast.map(c=>c.character_id).sort()]);
   const left=shot.cast[0].character_id;
   if(!leftByPair.has(key))leftByPair.set(key,left);
   else if(left!==leftByPair.get(key)){
     shot.cast.reverse();
     shot.lead=1-shot.lead
   }
   shot.cast[0].facing=1;
   shot.cast[1].facing=-1
 }
}
keepEyelines(shots);
function blocking(s){
 const count=s.cast.length, walking=s.cast.every(c=>c.action==='walking');
 const v=E(0,1,u);
 return s.cast.map((c,j)=>{
  const side=c.facing;
  const z=(count===3?.98:count===2?1.29:1.5)*c.scale/1.60;
  const depth=s.contact?0:count===1?0:j===s.lead?0:.045;
  let x=count===3?[95,261,426][j]:count===2?[140,383][j]:
     ['door','working'].includes(c.action)?264-side*81:261-side*14;
  let dx=0,doorOffset=0;
  if(s.contact){
    // Each head has radius 61 in local units. Move each character once,
    // leaving room for the face and hair at the actor's actual scale.
    const gap=(s.contact==='hugging'?68:88)*z;
    dx=side*(143-gap)*E(0,.6,u);
    x=262-side*143
  }else if(c.action==='door'){
    dx=side*54*z*E(.06,.83,u);
    doorOffset=58-side*dx/z
  }else if(c.action==='walking'){
    // Full travel in a tracking shot, a smaller approach when a listener is waiting.
    const distance=walking?(count===1?236:166):count===2?59:18;
    dx=side*distance*(.74*u+.26*v-.5)
  }
  x+=dx;
  return {x,y:(count===3?623:646)-z*250,z,c,side,j,walk:dx/z,doorOffset,depth}
 })
}
function aim(s,actors,lens,v){
 const count=actors.length,main=actors[s.lead];
 const person=lens==='reaction'&&count===2?actors[1-s.lead]:main;
 const {x,y,z,side}=person;
 const move=s.camera==='static shot'?0:s.camera==='slow zoom out'?1-v:v;
 const sign=(s.light||1)*(k%2===0?1:-1);
 const arc=sign*(.5-move)*82;
 const view=(xx,yy,size,cx=256,cy=338,orbit=arc,pitch=0)=>focusOn(xx,yy,size,cx,cy,orbit,pitch);
 const group=actors.reduce((a,b)=>a+b.x,0)/count;
 const high=s.camera==='vertical pan'?(1-move)*91:0;
 const wide=view(262,388,.96+.05*move,261,390,arc,-28);
 const tight=view(x,y+high,Math.min(3.3,(2.28+.44*move)/z),261-18*side,307,side*(37+42*move),28-63*move);
 if(lens==='reaction'){
   tight.size=1/(1/tight.size-person.depth);
   tight.orbit=side*(86-27*move);return tight
 }
 if(lens==='track'||lens==='wide'&&actors.every(a=>a.c.action==='walking')){
   return view(group,380,count>1?.97:1.07+.06*move,258-side*18+side*19*move,374,-side*115*(move-.5),-8)
 }
 if(lens==='wide'){
   if(s.camera==='vertical pan')wide.y+=high;
   return wide
 }
 if(lens==='together'){
   return view(262+side*(1-move)*11,367,1.01+.12*move,259,369,arc,32)
 }
 if(lens==='hands'){
   const hand=actors.reduce((sum,b)=>sum+(b.y+108*b.z)/count,0);
   return view(262,hand,2.24+.32*move,257,375,arc,77)
 }
 if(lens==='screen'){
   const [hx,hy]=grip(person.c);
   return view(x+z*hx,y+z*(hy-13),min(8,6.9/z+.5*move),250,359,-side*22,44)
 }
 if(lens==='desk')return view(x+side*z*37,y+z*99,2.22+.54*move,249,381,side*53,96);
 if(lens==='handle')return view(x+side*z*(person.doorOffset+hinge()),y+114*z,2.29+.66*move,258,374,side*75,-16);
 if(lens==='portrait')return tight;
 return view(x+(person.c.action==='phone'?24*side*z:0),y+high,
   min(2.6,(1.67+.38*move)/z),254,316,-side*arc,50-78*move)
}
function take(s,actors){
 const duration=s.end-s.start;
 if(s.camera==='static shot'&&!s.second)return focusOn(262,388,.98,261,390,0,0);
 const v=ramp(u),at=t-s.cut;
 const before=aim(s,actors,s.lens,s.second?ramp((t-s.start)/(s.cut-s.start)):v);
 if(!s.second){
    if(s.camera==='slow zoom out')return between(before,aim(s,actors,'wide',1),v);
    if(s.camera==='slow zoom in'&&s.lens!=='wide'&&!s.contact)
     return between(before,aim(s,actors,'portrait',v),v);
    return before
 }
 const after=aim(s,actors,s.second,ramp(at/(s.end-s.cut)));
 if(s.transition==='dolly'){
    const d=min(.86,duration*.39);
    const blend=ramp(at/d+.61);
    const c=between(before,after,blend);
    // Ease in log magnification so the final approach does not hit a wall.
    c.size=before.size*(after.size/before.size)**blend;
    return c
 }
 return at>=0?after:before
}
// Insert from above the working hand. Position of the pen controls the wet ink.
function overhead(s){
 const phase=cl((t-s.cut)/(s.end-s.cut)),v=E(.03,.9,phase);
 const cam=camera(focusOn(250,360,1+.20*v,250,360,-33,65));
 setView(cam);
 r(0,0,540,960,0,'@desk');
 for(let i=0;i<19;i++){
  const y=i*59-50+v*42;
  line(0,y,540,y-43,'#542a2a48',1.8);
  line(30,y+5,399,y-23,'#ffc96740',1.5)
 }
 G(253,363,1+.21*v,-8+4*v);
 r(-144,-196,321,444,12,'#1c182454');
 for(let i=3;i>=0;i--)r(-161+i*3,-216+i*5,317,436,6,i?'#dfc695':'#fffae9',ink,2);
 line(-110,-211,-110,210,'#e59d83',2);
 for(let j=0;j<11;j++)line(-137,j*33-127,139,j*33-127,'#7ea5b7',1.3);
 for(let j=0;j<8;j++){
  o(-144,-170+j*49,6,6,ink);line(-172,-170+j*49,-145,-170+j*49,'#dda758',6)
 }
 r(-79,-184,91,12,6,sea);
 for(let j=0;j<4;j++)for(let i=0;i<4;i++)
   line(-81+i*50,-137+j*33,-44+i*50-(i===3?16:0),-137+j*33,'#435579',5);
 const point=i=>[-82+i*2,1-7*sin(i*.7)+2*cos(i*1.4)+3*sin(i*.23)];
 const index=Math.floor(100*E(.03,.85,phase));
 let [x,y]=point(index);
 for(let i=1;i<=index;i++)line(...point(i-1),...point(i),'#243759',3);
 const a=26+7*sin(phase*12);
 G(x,y,1,a);
 p('M0 0L-8 -23L8 -23Z','#eac191',ink,2);
 r(-8,-183,16,163,3,'@brass',ink,2);
 r(-8,-184,16,16,4,red,ink,2);
 line(0,-59,115,58,ink,18);line(115,58,405,130,ink,18);
 o(0,-60,15,15,'@skin',ink,4);
 end();end();
 r(0,0,540,960,0,'@vignette');
 return cam
}
function pose(s,frame){
 if(s.second==='overhead'&&t>=s.cut)return overhead(s);
 const world=blocking(s);
 const cam=camera(take(s,world));
 setView(cam);
 const actors=world.map(a=>{
   const h=cam.project(a.x,a.y,a.depth);
   return {...a,x:h.x,y:h.y,z:a.z*h.z}
 });
 layer(s,false,cam.x);
 const reverse=s.transition==='reverse'&&t>=s.cut&&actors.length===2;
 const portrait=s.lens==='portrait'&&actors.length===2&&(!s.second||t<s.cut)&&!s.contact&&s.transition!=='dolly';
 const shoulderView=(reverse||portrait)&&actors.every(a=>!['walking','phone'].includes(a.c.action));
 const viewer=reverse?s.lead:1-s.lead;
 for(const b of actors){
    if(b.c.action==='door')door(b.x+b.side*b.doorOffset*b.z,b.y,b.z,b.side)
 }
 for(const b of actors.slice().sort((a,b)=>b.depth-a.depth)){
   if(shoulderView&&b.j===viewer)continue;
   actor(b,s,frame)
 }
 if(s.contact){
    const [l,r]=actors,A=E(.03,.62,u),hug=s.contact==='hugging';
    const center=(l.x*r.z+r.x*l.z)/(l.z+r.z);
    const cy=(l.y+r.y)/2+(hug?92:108)*(l.z+r.z)/2;
    for(const b of actors){
      const {x,y,z,side}=b;
      const X=ler(x+side*z*48,center+side*(hug?42*z:0),A);
      const Y=ler(y+z*142,cy+(hug?side*12*z:0),A);
      G(x,y,z);reachArm(side*31,77,(X-x)/z,(Y-y)/z,side,6.5);end()
    }
 }
 if(shoulderView){
    const listener=actors[viewer],role=listener.c.style==='long_hair'?'woman':'man';
    n=identity(listener.c);
    shoulder(role,viewer===0?-1:1,haircolor(role),palette[n%palette.length],1,cam.x*.18)
 }
 layer(s,true,cam.x);
 return cam
}
for(let num=+process.argv[2];num<+process.argv[3];num++){
 t=num/30;k=max(0,shots.findLastIndex(s=>s.start<=t+.016));let shot=shots[k];
 u=cl((t-shot.start)/(shot.end-shot.start));out='';
 const cam=pose(shot,num);
 emitFrame(num,shot.board,shot.board+story.rooms,cam)
}
