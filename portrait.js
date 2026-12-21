const {sin,cos,PI,abs,min,max,sqrt,pow}=Math,cl=x=>min(1,max(0,x)),ler=(a,b,k)=>a+(b-a)*k,
ease=x=>cl(x)**2*(3-2*cl(x)),E=(a,b,u)=>ease((u-a)/(b-a)),pop=x=>1-Math.cos(cl(x)*PI*2.42)*Math.exp(-6*cl(x)),osc=(a,f=1)=>a*sin(t*f);
let t=0,k=0,u=0,out='',talk=0;
let ink='#352338',iv='#fff6df',gold='#f2b33e',red='#a12939',wine='#661737',sea='#127482',white='#fffdf4';
const stop=(colors)=>colors.map((c,j)=>'<stop offset="'+(j/(colors.length-1))+'" stop-color="'+c+'"/>').join('');
let defs='<defs>';
for(let [n,cols] of Object.entries({skin:['#fffdf2','#fff6db','#efcba9'],royal:['#611539','#b52041','#ed5341','#a31439'],bake:['#0f455d','#127481','#2fa2a5','#164862'],blouse:['#faf3d4','#fffdf3','#d2c6ae'],brass:['#924119','#f5a536','#fff5a0','#ffc846','#ac5b28'],navy:['#192543','#344d85','#557abe'],cup:['#6f301d','#e39243','#fbd087','#b95b29','#793820'],scroll:['#eabf7b','#fff4c9','#fff7d3','#dfaa66'],desk:['#5a2923','#a4532b','#ce7747','#823b21'],light:['#fff7cd','#ffd083','#fab971']})){
 defs+='<linearGradient id="'+n+'" x1="0" x2="'+(n==='skin'?'.55':'1')+'" y1="0" y2="'+(n==='skin'?1:'.24')+'">'+stop(cols)+'</linearGradient>'}
defs+='<radialGradient id="glow"><stop stop-color="#ffed94" stop-opacity=".94"/><stop offset="1" stop-color="#ffae41" stop-opacity="0"/></radialGradient><radialGradient id="vignette" r=".71"><stop offset=".46" stop-color="#2d1123" stop-opacity="0"/><stop offset="1" stop-color="#190921" stop-opacity=".54"/></radialGradient></defs>';
const c=n=>n&&n[0]=='@'?'url(#'+n.slice(1)+')':n||'none';
function pen(fill,stroke,w){return ' fill="'+c(fill)+'" stroke="'+c(stroke)+'" stroke-width="'+w+'"'}
function p(d,f='',s=ink,w=3){out+='<path d="'+d+'"'+pen(f,s,w)+'/>'}
function o(x,y,rx,ry,f='',s='',w=2){out+='<ellipse cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+ry+'"'+pen(f,s,w)+'/>'}
function r(x,y,a,b,d,f,s='',w=2){out+='<rect x="'+x+'" y="'+y+'" width="'+a+'" height="'+b+'" rx="'+d+'"'+pen(f,s,w)+'/>'}
function line(x,y,X,Y,s=ink,w=3){p('M'+x+' '+y+'L'+X+' '+Y,'',s,w)}
function G(x=0,y=0,sc=1,deg=0,sy=sc,alpha=1){out+='<g transform="translate('+x+' '+y+') rotate('+deg+') scale('+sc+' '+sy+')" opacity="'+cl(alpha)+'">'}
function end(){out+='</g>'}
function txt(str,x,y,size,f=ink,st='',w=0,font='Fraunces',weight=700){out+='<text x="'+x+'" y="'+y+'" text-anchor="middle" font-family="'+font+'" font-weight="'+weight+'" font-size="'+size+'"'+pen(f,st,w)+'>'+escapeXML(str)+'</text>'}
function glow(x,y,z,a){G(x,y,z,0,z,a);o(0,0,1,1,'@glow');end()}
function gem(x,y,s,col='#057187'){G(x,y,s);p('M0 -10L7 0 0 10 -7 0Z',col,'#ffe59d',2);o(-1,-3,1.7,2.3,white);end()}
function spark(x,y,z,angle=0){G(x,y,z,angle);p('M0 -12Q1 -2 9 0Q1 1 0 12Q-1 2 -9 0Q-1 -2 0 -12','#fffbc8','');end()}
function face(role,m,side,b,sp,tilt,blink,look){
 G(0,0,1,tilt);
 o(0,0,61,61,'@skin',ink,3.4);p('M-52 18Q-41 52 0 54Q35 57 53 17Q40 59 0 59Q-38 58 -52 18','#c28861','',0);p('M-55 4Q-54 -32 -22 -48','','#fffef5',3);
 hairline(role);
 G(side*9,2,1);
 const surprise=['shock','fear','gasp'].includes(m),mad=['mad','smug','laugh'].includes(m),happy=['grin','laugh','smug','smile'].includes(m);
 for(let j of [-1,1]){
  let x=j*(surprise?18:16),y=2;
  G(x,y,1);
  if(blink||m==='laugh'||m==='grin'||m==='chew'){p(m==='chew'?'M-8 0Q0 6 8 0':'M-8 2Q-1 -6 8 2','',ink,4.5)}
  else if(surprise){o(0,0,11,13,white,ink,2);o(look*3,1,4.5,6,ink);o(look*3+1.5,-1.3,1.45,1.6,white)}
  else if(m==='smug'||m==='doubt'){o(look*2,2,4.4,4.5,ink);line(-8,-1,8,-1,ink,4)}
  else {o(look*2,0,4.8,6.7,ink);o(look*2-1,-2.3,1.5,1.9,'white');}
  if(role==='woman'){G(j*10,12,1,0,1,.34);o(0,1,8.5,3.6,'#ee8a64');end()} let angle=(mad?-j*20:surprise||m==='worry'?j*19:m==='doubt'&&j===1?21:j*-3);
  G(0,surprise?-19:(m==='doubt'&&j===1?-20:-12)+sin(b)*1.2,1,angle);p('M-9 0Q-2 -3 8 0','',ink,role==='boss'?5.7:4.1);end();
  end()
 }
 const king=role==='boss';
 G(0,king?28:22,1);
 if(m==='curious'){o(1,2,4.8,5.7,ink)} else if(m==='eat'){o(0,0,21,14,ink);p('M-13 8Q-6 -1 13 7Q2 16 -13 8','#e57772','')}
 else if(m==='chew'){o(0,0,6,3.3,ink);p('M-17 1q-7 4 0 9M17 1q7 4 0 9','',ink,2.5)}
 else if(m==='laugh'||m==='grin'){p('M-17 -2Q0 1 17 -3Q15 16 0 16Q-14 16 -17 -2Z',ink);p('M-15 -2Q0 2 15 -3L12 3Q0 6 -12 3Z',white,'');o(1,11,7,3,'#e57674')}
 else if(sp>.16||surprise){let rx=surprise?6:10;G(0,2,1);o(0,0,rx,2+sp*7+(surprise?3:0),ink);if(sp>.5)o(0,3,rx*.52,1.9,'#ff9074');end()}
 else p(happy?'M-10 0Q-1 10 12 -2':m==='doubt'||m==='still'?'M-9 2L9 1':'M-10 4Q0 -4 10 4','',ink,3.6);
 end()
 if(king)p('M0 15Q-8 5 -17 13Q-20 18 -26 15Q-20 27 0 19Q18 28 25 14Q19 18 15 13Q7 7 0 15',ink,ink,1); if(m==='fear'){p('M33 -15Q48 3 42 9Q32 14 32 4Z','#78cddd','#42709d',1.4);o(36,2,1.5,3,white)}
 end();end();
}

const escapeXML=v=>String(v).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const story=require('./story.json'), levels=story.levels, shots=story.shots; let n=story.seed;
const font='DejaVu Sans';
function label(w,x,y,size,color=ink,len=440){
 const width=[...String(w)].reduce((v,ch)=>v+('I1il. ,.:\'!'.includes(ch)?.4:'MmwW@'.includes(ch)?1.06:/[A-Z]/.test(ch)?.82:.72),0);
 txt(w,x,y,Math.min(size,len/width),color,'',0,font,800)
}
function haircolor(role){
 return role==='woman'?['#522536','#502f29','#36273d','#703932','#342130','#7d3d2d'][n%6]:role==='boss'?'#493040':['#252435','#532c35','#443044','#652d23','#352034','#302b49'][n%6]
}
function hairline(role){
 let woman=role==='woman',h=haircolor(role),variation=n%4;
 if(woman){
  p('M-61 15 Q-78 -50 -27 -66Q20 -86 52 -50Q75 -30 60 20Q48 -5 33 -37Q9 -12 -46 -19Q-53 -1 -61 15Z',h,ink,3);
  p('M-51 -31Q-19 -26 15 -48M6 -26L-11 -25M41 -42L51 -23','','#a45847',2.3);
  if(n%2===0){
   p('M-60 -20Q-46 -78 23 -58Q49 -50 60 -20Q41 -70 -3 -70Q-53 -70 -60 -20Z',n%3?'#f57b60':'#fbbe41',ink,1.9);
   G(-35,-55,1,18);p('M1 0Q-19 -22 -25 -13L-22 2L-24 12Q-12 13 1 0L12 10Q26 23 23 -1Q31 -16 15 -11Z','#ed6043',ink,2.5);o(0,0,6,6,gold,ink,2);end()
  }
  for(let j of [-1,1])o(56*j,21,3.7,4.9,gold,ink,1.8)
 }else{
  p(variation===1?'M-59 3Q-74 -61 -21 -58Q-25 -69 -9 -75Q5 -62 43 -71Q42 -58 35 -58Q72 -54 60 2L43 -30Q-4 -22 -34 -34Z':
    'M-60 3Q-76 -42 -40 -54L-51 -67Q-34 -65 -26 -61Q-8 -80 25 -70L54 -77L48 -61Q72 -56 57 -36Q66 -28 61 2L43 -28Q15 -11 -25 -27L-42 -31Z',h,ink,3);
  p('M-39 -44Q-4 -57 22 -53M18 -38Q39 -41 47 -50','','#875552',2.8);
  if(variation===3||role==='boss'){
   for(let j of [-1,1]) o(j*20,4,16,15,'',ink,2.6);
   line(-4,2,4,2,ink,2.5)
  }
 }
}
