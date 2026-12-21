// World units are 540 x 960. All motion and cuts use the narration clock.
const palette=['#197583','#b53d53','#dc8737','#44548b','#21816d','#80548b'];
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
function arm(side,x,y,elbow=1,skin=true){
 const sx=side*32,sy=78,dx=x-sx,dy=y-sy,d=Math.hypot(dx,dy)||1;
 const lift=min(18,sqrt(max(0,43*43-d*d/4)))*side*elbow;
 const ex=(sx+x)/2+lift*dy/d,ey=(sy+y)/2-lift*dx/d;
 p('M'+sx+' '+sy+'L'+ex+' '+ey+'L'+x+' '+y,'',ink,7.7);
 if(skin)o(x,y,6.7,6.7,'@skin',ink,2.2)
}
function actor(body,shot,frame){
 let {c,x,y,z,side,j}=body;
 n=story.seed+[0,3,5][c.index];
 const role=c.style==='long_hair'?'woman':'man',a=c.action;
 const phase=3.5*t+1.3*c.index,breath=sin(phase),beat=E(.12,.74,u);
 const m=u>c.switch?c.after:c.before;
 const down=(a==='lowering the head'||a==='crying'?beat:m==='worry'?.4:0);
 const talking=shot.speaker===c.character_id?(levels[frame]||0):0;
 const seated=['working','sitting'].includes(a);
 const pace=a==='walking'?1:['door','hugging'].includes(a)?1-E(.4,.75,u):0;
 const stride=sin(body.walk)*pace;
 const rise=breath*1.6-abs(stride)*6+down*3;
 const top=palette[n%palette.length];
 if(seated)chair(x,y,z);
 G(x,y,z);
 o(0,254,65,9,'#291c3642');o(0,254,48,5,'#1f182542');
 for(let sign of [-1,1]){
  let push=sign*stride;
  let foot=sign*14+side*push*29,fy=248-max(0,sign*cos(body.walk))*22*pace;
  let knee=foot*.61+side*(4+abs(stride)*10),ky=196+rise*.5;
  if(seated){knee=side*34+sign*17;ky=174;foot=knee+side*2;}
  p('M'+sign*10+' '+(143+rise)+'L'+knee+' '+ky+'L'+foot+' '+fy,'',ink,8.2);
  r(foot+(side>0?-6:-16),fy-4,22,9,4,ink,ink,1.8);line(foot-4,fy+5,foot+7,fy+5,'#e3a878',1.6)
 }
 G(0,rise);
 if(role==='woman'){
  let h=haircolor(role);
  p('M-62 -8Q-76 33 -66 77Q-30 100 2 88Q53 103 68 68L61 -12Z',h,ink,3)
 }
 // Tailored clothing and cuffs identify a character across all sets.
 p('M-36 71Q-30 47 0 48Q36 49 37 73L33 149Q0 158 -34 149Z',top,ink,3.4);
 p('M-30 72L-22 128Q-2 143 34 128L33 149Q1 158 -34 149Z','#230c2327','');
 p('M-37 57Q2 80 37 57L36 70L0 85L-36 70Z',role==='woman'?'#ffd577':'#f4f1d8',ink,2.8);
 if(role==='woman'){p('M0 78L-12 99L1 96L7 86L15 107L20 98L9 78Z','#f4b648',ink,2)}
 else{line(0,82,0,149,ink,1.7);for(let j=0;j<3;j++)o(-5,94+j*16,1.8,1.8,iv);r(8,90,16,11,2,'#ffffff35',ink,1.4)}
 let far=[-side*(47+3*breath),146+breath],near=[side*(47+5*breath),144-2*breath];
 if(a==='walking'){near=[side*(46-28*stride),140-12*abs(stride)];far=[-side*(46-28*stride),138-14*abs(stride)]}
 if(a==='arguing'){near=[side*(68+19*beat),92-49*beat+10*sin(phase*1.6)];far=[-side*43,108+breath*7]}
 if(a==='lowering the head'){near=[side*(43-31*beat),137-46*beat];far=[-side*(44-39*beat),139-29*beat]}
 if(a==='sitting'){near=[side*43,152];far=[-side*16,147]}
 if(a==='working'){near=[side*(45+14*sin(t*7)),121+3*cos(t*13)];far=[-side*8,121]}
 if(a==='phone'){near=[side*(58+6*beat),122-39*beat+breath];far=[side*(14+20*beat),127-30*beat]}
 if(a==='door'){near=[side*(62-11*beat),113-24*beat]}
 if(a==='comforting'||a==='smiling'||shot.speaker===c.character_id&&a==='standing'){
  near=[side*(51+22*beat),140-46*beat+7*breath]
 }
 if(shot.contact){near=[side*(47+42*beat),140-32*beat];if(a==='hugging')far=[side*12,96]}
 if(a==='crying'){far=[-side*40,119-37*beat];near=[side*35,124-95*beat]}
 arm(-side,...far);
 const tilt=side*(sin(phase)*1.6+12*down+(a==='phone'?8:0)+(m==='shock'?-6*(1-beat):0));
 const blink=((t+.81*c.index+.37)%3.23)<.11;
 G(side*down*8,down*7);
 face(role,m,side,phase,talking,tilt,blink,side*(1-.6*down)+.35*sin(1.8*t));
 if(a==='crying'||m==='sad'&&c.moved){
  for(let r of [-1,1]){let e=(t*.71+r*.21)%1;if(e<0)continue;
    G(r*22+side*9,13+e*32,1,0,1,1-e);p('M0 -5Q8 5 0 6Q-8 4 0 -5','#83d2ed','#397092',1);end()}
 }
 end();
 if(!shot.contact)arm(side,...near);
 if(a==='phone'){screen(near[0],near[1]-13,.52,side*6,beat,shot.message);o(near[0]-side*15,near[1],5,6,'@skin',ink,2)}
 if(a==='working'){
  G(0,0,side,0,1);r(-45,123,162,12,3,'@scroll',ink,3);for(let e of [-31,101])r(e,135,8,114,1,'@desk',ink,2);
  r(6,114,64,9,2,iv,ink,1.8);line(side*near[0]-5,119,side*near[0]+8,92,gold,4);o(side*near[0],109,6,6,'@skin',ink,2);end()
 }
 end();end()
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
   for(let i=1;i<=24;i++){
    const near=i%6===1;
    let X=((i*317+sin(t*.61+i)*14+pan*(near?2.2:.7)+720)%660)-54,Y=(i*133+5800-t*(4+i%7))%1000-22;
    if(near){if(X<64||X>467)glow(X,Y,26,.24)}
    else{G(X,Y,1,0,1,.26+.19*sin(2*t+i*4));o(0,0,1.9,1.9,'#fffac9');end()}
   }
 }
}
function pose(s,frame){
 let v=E(0,1,u),chars=s.cast,count=chars.length;
 const full=count===3?1.02:count===2?1.36:1.55;
 const hug=s.contact==='hugging',holding=s.contact==='holding hands',foot=count===3?632:651;
 let actors=chars.map((c,j)=>{
   let side=c.facing,z=full*c.scale/1.6;
   let x=count===3?[99,265,428][j]:count===2?[135,388][j]:c.action==='door'||c.action==='working'?267-side*85:261-side*14;
   let dx=0;
   if(s.contact){
     const gap=hug?89:117;
     dx=side*(148-gap)*E(0,.6,u);
     x=262-side*148+dx;
   }
   else if(c.action==='walking'||c.action==='door'){
     let stride=(count===1&&c.action==='walking'?187:count===1?62:count===2?41:19);
     dx=side*stride*(v-.5);x+=dx;
   }
   return {x,y:foot-z*250,z,c,side,j,walk:Math.PI*dx/(z*52)}
 });
 let person=actors[s.lead];
 let lens=s.lens;
 let camV=E(0,1,(t-s.cut)/max(.1,s.end-s.cut));
 if(s.second&&t>=s.cut)lens=s.second;
 else camV=E(0,1,(t-s.start)/((s.second?s.cut:s.end)-s.start));
 const move=k%4===2?1-camV:camV;
 let targetX=person.x,targetY=person.y,cy=308,zoom=1;
 if(lens==='wide'||lens==='track'){
    targetX=lens==='track'?person.x:262;targetY=397;cy=393;
    zoom=1+.043*move
 }else if(lens==='together'){
    targetX=262;targetY=actors.reduce((a,b)=>a+b.y,0)/count+65;cy=376;zoom=1.11+.083*move;
 }else if(lens==='hands'){
    targetX=262;targetY=person.y+person.z*99;cy=374;zoom=1.82+.29*move;
 }else if(lens==='screen'){
    targetX+=person.side*person.z*61;targetY+=person.z*73;cy=370;zoom=3.83+.42*move;
 }else if(lens==='desk'){
    targetX+=person.side*person.z*41;targetY+=person.z*100;cy=360;zoom=2.5+.29*move;
 }else{
    zoom=(lens==='portrait'?2.51+.23*move:1.91+.18*move)/person.z;
    if(lens==='reaction'&&count===2){
       let other=actors[1-s.lead];targetX=other.x;targetY=other.y;zoom=2.31/other.z
    }
 }
 if(lens==='portrait'||lens==='reaction')targetY+=5;
 let offset=269-targetX*zoom,up=cy-targetY*zoom;
 const pan=(269-targetX)*.21+13*sin(t*.66)+s.light*(move-.5)*22;
 let boardZoom=1.18+min(1.05,(zoom-1)*.44)+.065*move;
 let drift=max(-1,min(1,pan/72))*min(66,(boardZoom-1)*243);
 let vertical=16*sin(t*.42)+min(58,(zoom-1)*32);
 layer(s,false,drift);
 G(offset,up,zoom);
 for(let a of actors)if(a.c.action==='door')door(a.x+a.side*58*a.z,a.y,a.z,a.side);
 for(let a of actors)actor(a,s,frame);
 if(s.contact){
   const [l,r]=actors,A=E(.03,.62,u);
   let cy=ler(l.y+142*l.z,(l.y+r.y)/2+(hug?92:108)*(l.z+r.z)/2,A);
   for(let b of actors){
    let {x,y,z,side}=b;
    let X=ler(x+side*z*48,262+side*(hug?106:0),A),Y=ler(y+z*142,cy+(hug?side*12:0),A);
    let from=x+side*31*z,start=y+77*z;
    p('M'+from+' '+start+'Q'+ler(from,X,.47)+' '+(Y+21*z)+' '+X+' '+Y,'',ink,7.6*z);
    o(X,Y,6.4*z,6.4*z,'@skin',ink,2.4)
   }
 }
 end();layer(s,true,drift);
 return [s.board+(zoom>1.36?story.rooms:0),boardZoom,drift,vertical]
}
for(let num=+process.argv[2];num<+process.argv[3];num++){
 t=num/30;k=max(0,shots.findLastIndex(s=>s.start<=t+.016));let shot=shots[k];
 u=cl((t-shot.start)/(shot.end-shot.start));out='';
 let values=pose(shot,num);
 if(out.includes('NaN')||out.includes('undefined'))throw Error('Bad pose '+k);
 console.log(num+' '+values.join(' ')+' <svg xmlns="http://www.w3.org/2000/svg" width="540" height="960" stroke-linecap="round" stroke-linejoin="round">'+defs+out+'</svg>');
}
