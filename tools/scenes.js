/* ---------- EP.10 장면: 정답 대신 꿀 한 방울 — 강화학습 (파트 1~10) ----------
   모든 자취·색 구름·화살표·곡선은 실험 기록 D(tools/experiment.py, 시드 0~4)에서 온 값으로 그린다.
   좌표: 격자점 (x1, x2, x3) = (x, y, z), 0~6. x2가 높이(위쪽 축). */
const WD=D.world, NG=WD.n, KEY_=D.key, CUR=D.curve, SN=D.snapshots, PA=D.paths, WB=D.world_b;
const WEBSET=new Set(WD.webs.map(p=>p.join(","))), GAP=WD.gap, HONEY=WD.honey, START=WD.start;
const idx=(x,y,z)=>(x*NG+y)*NG+z;
const DIRS=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];
const FACES={};["f_x1","f_x2","f_x3","f_haru","f_fly","f_jup","f_doc"].forEach(k=>{const im=new Image();im.src=HARU[k];FACES[k]=im});
const f3=v=>v.toFixed(3);
const NARROW=()=>W<560;
const pctS=v=>Math.round(v*100)+"%";
const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;

/* 카메라: 격자 0~6을 무대 가운데에 */
function cam(o={}){const s=Math.min((o.w||W)/11,(H-40)/(NARROW()?12:10))*(o.zoom||1);
  return cam3(o.cx??W/2,o.cy??H*(NARROW()?.64:.6),s,o.T||0,{yaw:o.yaw??.72,pit:o.pit??.42,center:o.center||[3,2.6,3],dist:o.dist||34})}
/* 바닥 격자와 세 축 (축 끝에 X1 · X2 · X3) */
function axesR(pr,o={}){const al=o.al??1;c.lineWidth=1;
  for(let i=0;i<=6;i++){c.strokeStyle=C.grid;c.globalAlpha=.8*al;let a=pr(i,0,0),b=pr(i,0,6);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();a=pr(0,0,i);b=pr(6,0,i);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}c.globalAlpha=1;
  const AXN=[["x1",C.X,"f_x1"],["x2 높이",C.Y,"f_x2"],["x3",C.Z,"f_x3"]];
  AXN.forEach(([n,col,fk],j)=>{const e=[0,0,0];e[j]=7.4;const o0=pr(0,0,0),p=pr(...e);c.globalAlpha=al;c.strokeStyle=col;c.lineWidth=2.6;c.beginPath();c.moveTo(o0[0],o0[1]);c.lineTo(p[0],p[1]);c.stroke();
    const e2=e.slice();e2[j]-=.5;const q=pr(...e2),ang=Math.atan2(p[1]-q[1],p[0]-q[0]);c.fillStyle=col;c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(p[0]-9*Math.cos(ang-.4),p[1]-9*Math.sin(ang-.4));c.lineTo(p[0]-9*Math.cos(ang+.4),p[1]-9*Math.sin(ang+.4));c.fill();
    const lx=p[0]+16*Math.cos(ang),ly=p[1]+16*Math.sin(ang);
    if(!o.noFace){const fi=FACES[fk],r=NARROW()?11:15;c.save();c.beginPath();c.arc(lx,ly-r-4,r,0,7);c.fillStyle="#fff";c.fill();if(fi.complete&&fi.naturalWidth){c.clip();c.drawImage(fi,lx-r,ly-2*r-4,2*r,2*r)}c.restore();c.strokeStyle=col;c.lineWidth=2.2;c.beginPath();c.arc(lx,ly-r-4,r,0,7);c.stroke()}
    txt(n,lx,ly+10,{a:"center",s:NARROW()?11:13,w:800,col});
    for(let t=2;t<=6;t+=2){const v=[0,0,0];v[j]=t;const L=pr(...v);txt(String(t),L[0]+(j===1?-9:0),L[1]+(j===1?4:14),{a:j===1?"right":"center",s:9,mono:1,w:600,col,al:.9*al})}c.globalAlpha=1});
  const o0=pr(0,0,0);txt("(0, 0, 0)",o0[0]-6,o0[1]+16,{a:"right",s:10,mono:1,w:600,col:C.mute,al})}
/* 격자점 343곳: 작은 점 */
function lattice(pr,al=.35,skip){for(let x=0;x<NG;x++)for(let y=0;y<NG;y++)for(let z=0;z<NG;z++){if(skip&&skip(x,y,z))continue;if(WEBSET.has(x+","+y+","+z))continue;const s=pr(x,y,z);c.globalAlpha=al;c.fillStyle=C.mute;c.fillRect(s[0]-1,s[1]-1,2,2)}c.globalAlpha=1}
/* 거미줄 벽: x = 3 평면, 구멍 하나 */
function webWall(pr,al=1){const q=[[3,0,0],[3,6,0],[3,6,6],[3,0,6]].map(v=>pr(...v));c.beginPath();q.forEach((s,i)=>i?c.lineTo(s[0],s[1]):c.moveTo(s[0],s[1]));c.closePath();c.globalAlpha=.13*al;c.fillStyle=C.dash;c.fill();c.globalAlpha=.55*al;c.strokeStyle=C.dash;c.lineWidth=1.2;c.stroke();
  c.lineWidth=.7;c.globalAlpha=.35*al;for(let i=0;i<=6;i++){let a=pr(3,i,0),b=pr(3,i,6);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();a=pr(3,0,i);b=pr(3,6,i);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}
  const g=pr(...GAP);c.globalAlpha=al;c.beginPath();c.arc(g[0],g[1],NARROW()?6:8,0,7);c.fillStyle=C.bg;c.fill();c.strokeStyle=C.sum;c.lineWidth=2;c.setLineDash([3,3]);c.stroke();c.setLineDash([]);c.globalAlpha=1;
  if(!NARROW())txt("구멍 (3, 5, 1)",g[0]+12,g[1]-8,{s:10,w:700,mono:1,col:C.sum,al})}
/* 꿀 한 방울 */
function honey(pr,p,o={}){const s=pr(...p),r=(o.r||(NARROW()?8:11))*(1+(REDUCE?0:.08*Math.sin((o.T||0)*3)));c.globalAlpha=(o.al??1)*.25;c.beginPath();c.arc(s[0],s[1],r*2,0,7);c.fillStyle=o.col||C.sum;c.fill();c.globalAlpha=o.al??1;c.beginPath();c.arc(s[0],s[1],r,0,7);c.fill();c.strokeStyle=C.ink;c.lineWidth=1.5;c.stroke();c.globalAlpha=1;
  if(o.label)txt(o.label,s[0]+r+5,s[1]+4,{s:NARROW()?10:12,w:800,col:o.col||C.sum,al:o.al??1})}
/* 자취: k(0~1)만큼 그리고 끝에 초파리 얼굴 */
function trail(pr,path,col,k=1,o={}){const n=path.length,m=Math.max(1,Math.min(n,Math.floor(1+(n-1)*k)));c.save();c.globalAlpha=o.al??1;c.strokeStyle=col;c.lineWidth=o.lw||2.4;c.lineJoin="round";if(o.dash)c.setLineDash(o.dash);c.beginPath();
  for(let i=0;i<m;i++){const s=pr(...path[i]);i?c.lineTo(s[0],s[1]):c.moveTo(s[0],s[1])}c.stroke();c.restore();
  if(o.fly!==false){const h=pr(...path[m-1]),r=NARROW()?9:12,fi=FACES.f_fly;c.save();c.beginPath();c.arc(h[0],h[1],r,0,7);c.fillStyle="#fff";c.fill();if(fi.complete&&fi.naturalWidth){c.clip();c.drawImage(fi,h[0]-r,h[1]-r,2*r,2*r)}c.restore();c.strokeStyle=col;c.lineWidth=2;c.beginPath();c.arc(h[0],h[1],r,0,7);c.stroke()}
  if(o.endX&&m===n){const e=pr(...path[n-1]);c.strokeStyle=C.plain;c.lineWidth=2.4;c.beginPath();c.moveTo(e[0]-6,e[1]-6);c.lineTo(e[0]+6,e[1]+6);c.moveTo(e[0]+6,e[1]-6);c.lineTo(e[0]-6,e[1]+6);c.stroke()}}
function chips(list,y){const NW=NARROW();let x=12;list.forEach(([a,b,col])=>{c.font=`800 ${NW?11:13}px ui-monospace,Menlo,monospace`;const w1=c.measureText(a).width;c.font=`600 ${NW?9:11}px system-ui`;const w2=c.measureText(b).width,w=w1+w2+22;
  if(x+w>W-8){x=12;y+=NW?26:30}rr(x,y,w,NW?22:26,6);c.fillStyle=C.panel;c.fill();c.strokeStyle=col;c.lineWidth=1.4;c.stroke();txt(a,x+8,y+(NW?15:18),{s:NW?11:13,w:800,mono:1,col});txt(b,x+14+w1,y+(NW?15:17),{s:NW?9:11,w:600,col:C.mute});x+=w+8})}
const CUR_B=WB.cases.find(x=>x.case==="curious"),FOUND_B=mean(CUR_B.first_found);
const KEY=()=>[[`${KEY_.random_steps} → ${KEY_.learned_steps}`,"걸음 · 무작위 → 학습 뒤 (최단 18)",C.sum],[`${Math.round(KEY_.first_90pct_episode_mean)}회`,"성공률 90%를 넘긴 학습",C.drop],[`0% → ${pctS(CUR_B.big_honey_rate)}`,"만약 B · 보통 → 호기심 초파리",C.vio]];
/* 값 → 색: 낮음 회색, 높음 금색 (음수는 붉은 기운) */
const vcol=v=>v>0?mix(C.off,C.sum,Math.min(1,v)):mix(C.off,C.plain,Math.min(1,-v/.08)*.6);
function vcloud(pr,V,o={}){const pts=[];for(let x=0;x<NG;x++)for(let y=0;y<NG;y++)for(let z=0;z<NG;z++){const k=x+","+y+","+z;if(WEBSET.has(k))continue;const v=V[idx(x,y,z)];pts.push([pr(x,y,z),v])}
  pts.sort((a,b)=>a[0][2]-b[0][2]).forEach(([s,v])=>{const r=(NARROW()?1.6:2.2)+(v>0?v*(NARROW()?3:4):0);c.globalAlpha=o.al??.9;c.beginPath();c.arc(s[0],s[1],r,0,7);c.fillStyle=vcol(v);c.fill()});c.globalAlpha=1}
/* 화살표 밭: V가 0이 아닌 자리(한 번이라도 고친 자리)만 */
function arrows(pr,snap,o={}){const L=.42;for(let x=0;x<NG;x++)for(let y=0;y<NG;y++)for(let z=0;z<NG;z++){const i=idx(x,y,z),v=snap.V[i];if(v===0||WEBSET.has(x+","+y+","+z))continue;if(o.layer!==undefined&&y!==o.layer)continue;
  const d=DIRS[snap.act[i]],a=pr(x,y,z),b=pr(x+d[0]*L,y+d[1]*L,z+d[2]*L),col=vcol(v);c.globalAlpha=o.al??.85;c.strokeStyle=col;c.lineWidth=1.6;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();
  const ang=Math.atan2(b[1]-a[1],b[0]-a[0]);c.fillStyle=col;c.beginPath();c.moveTo(b[0],b[1]);c.lineTo(b[0]-5*Math.cos(ang-.5),b[1]-5*Math.sin(ang-.5));c.lineTo(b[0]-5*Math.cos(ang+.5),b[1]-5*Math.sin(ang+.5));c.fill()}c.globalAlpha=1}
function worldBase(pr,T,o={}){axesR(pr,o);if(o.lat!==false)lattice(pr,o.latAl??.3);webWall(pr,o.webAl??1);honey(pr,HONEY,{T,label:NARROW()?"꿀":"꿀 +1"});const s=pr(...START);c.fillStyle=C.drop;c.fillRect(s[0]-4,s[1]-4,8,8)}
function note(lines,x,y,o={}){const NW=NARROW(),fs=NW?11:13,lh=fs+7;c.font=`700 ${fs}px system-ui`;const w=Math.max(...lines.map(l=>c.measureText(l[0]).width))+24,h=lines.length*lh+14;const X=o.right?W-w-x:x;panel(X,y,w,h);lines.forEach(([t,col],i)=>txt(t,X+12,y+lh*(i+1)-2,{s:fs,w:700,col:col||C.ink,mono:o.mono}))}

/* ---------- 1 인트로: 결과 먼저 ---------- */
function s1(si,f,T){const pr=cam({T});worldBase(pr,T);
  if(si>=1)trail(pr,PA.first,C.off,si===1?ease(f*1.3):1,{endX:1,fly:si===1});
  if(si>=2)trail(pr,PA.learned,C.sum,si===2?ease(f*1.3):1,{lw:3.2});
  if(si===1)badge("처음 비행 · 거미줄에 걸림",W/2,H-16,{s:NARROW()?11:13,col:C.mute});
  if(si===2)badge(`학습 뒤 · ${PA.learned.length-1}걸음 만에 꿀`,W/2,H-16,{s:NARROW()?11:13,col:C.sum});
  if(si>=3)chips(KEY(),10)}

/* ---------- 2 상태 공간과 보상 ---------- */
function s2(si,f,T){const pr=cam({T});axesR(pr);lattice(pr,si===0?.55:.25);const p0=[2,2,2],s=pr(...p0);
  if(si>=2){webWall(pr);honey(pr,HONEY,{T,label:"꿀 +1"})}
  if(si===0){c.beginPath();c.arc(s[0],s[1],7,0,7);c.fillStyle=C.drop;c.fill();badge("(x1, x2, x3) = (2, 2, 2)",s[0],s[1]-24,{s:NARROW()?11:13,col:C.drop});note([["격자점 7 × 7 × 7 = 343곳"],["점 하나 = 초파리가 있을 수 있는 자리",C.mute]],10,10)}
  if(si===1){const k=ease(f*1.4);DIRS.forEach((d,j)=>{const e=pr(p0[0]+d[0]*k,p0[1]+d[1]*k,p0[2]+d[2]*k),col=[C.X,C.X,C.Y,C.Y,C.Z,C.Z][j];c.strokeStyle=col;c.lineWidth=2.6;c.beginPath();c.moveTo(s[0],s[1]);c.lineTo(e[0],e[1]);c.stroke();c.beginPath();c.arc(e[0],e[1],4,0,7);c.fillStyle=col;c.fill();
      if(k>.9)txt(["+x1","−x1","+x2","−x2","+x3","−x3"][j],e[0]+(e[0]>s[0]?8:-8),e[1]+(e[1]>s[1]?14:-6),{a:e[0]>s[0]?"left":"right",s:11,w:800,mono:1,col})});
    trail(pr,[p0],C.drop,1);note([["행동 6가지: 한 축으로 한 걸음"],["벽에 부딪히면 제자리",C.mute]],10,10)}
  if(si>=2){const st=pr(...START);c.fillStyle=C.drop;c.fillRect(st[0]-4,st[1]-4,8,8);note([["꿀 +1 (끝)",C.sum],["거미줄 −1 (끝)",C.plain],["한 걸음 −0.01",C.mute]],10,10,{mono:1})}
  if(si===3)note([["343곳 × 6방향"],["= 숫자 2,058개",C.sum],["주판봇의 Q표",C.mute]],10,10,{right:1})}

/* ---------- 3 에피소드와 누적 보상 ---------- */
function s3(si,f,T){if(si<=1){const pr=cam({T});worldBase(pr,T,{latAl:.18});const R=PA.random,cols=[C.plain,C.drop,C.vio,C.cyan,C.X];
    R.forEach((p,i)=>{const k=si===0?ease(f*1.6-i*.12):1;if(k>0)trail(pr,p,cols[i],k,{lw:1.8,al:.85,endX:1,fly:si===0&&k<1})});
    badge(si===0?"무작위 비행 다섯 번 · 모두 거미줄":`무작위 200번 · 평균 ${KEY_.random_steps}걸음 · 꿀 ${pctS(KEY_.random_success)}`,W/2,H-16,{s:NARROW()?11:13,col:si===0?C.plain:C.ink});
    if(si===1)note([["에피소드 = 출발부터 끝까지 한 번"],["누적 보상 = 받은 보상을 모두 더한 값",C.mute]],10,10);return}
  const NW=NARROW(),m=chart(12,12,W-24,H-24,{xr:[0,19],yr:[0,1.05],xt:[1,6,12,18],yt:[0,.5,1],title:"꿀이 d걸음 떨어져 있으면 지금 얼마로 보일까 (꿀 1 × γ^(d−1))",yf:v=>v.toFixed(1)});
  const G=[[.95,C.sum],[.5,C.plain]],k=si===2?ease(f*1.4):1;
  G.forEach(([g,col],gi)=>{if(si===2&&gi===1)return;const xs=[],ys=[];for(let d=1;d<=18;d++){if(d>1+17*k)break;xs.push(d);ys.push(Math.pow(g,d-1))}pline(m,xs,ys,col,2.6,{dots:1});
    if(xs.length===18)txt(`γ ${g} → ${Math.pow(g,17).toFixed(3)}`,m.X(18)-4,m.Y(Math.pow(g,17))-10,{a:"right",s:NW?11:13,w:800,mono:1,col})});
  txt("떨어진 걸음 d",m.bx+m.bw,m.by+m.bh+18,{a:"right",s:10,col:C.mute})}

/* ---------- 4 가치 V: 색 구름 ---------- */
function s4(si,f,T){const pr=cam({T});axesR(pr,{al:.8});const snap=si===0?SN[0]:SN[SN.length-1];
  if(si===0){lattice(pr,.6);webWall(pr,.7);honey(pr,HONEY,{T});note([["학습 전: 모든 자리 값 = 0"]],10,10);return}
  webWall(pr,.6);vcloud(pr,snap.V,{al:si===2?ease(f*1.5):.9});honey(pr,HONEY,{T});
  if(si===1)note([["내 자리 값 ="],["  받은 보상 + 0.95 × 다음 자리 값",C.sum]],10,10,{mono:1});
  if(si>=2){/* 범례 */const NW=NARROW(),lx=12,ly=12;panel(lx,ly,NW?132:170,NW?44:50);for(let i=0;i<=20;i++){c.fillStyle=vcol(i/20);c.fillRect(lx+10+i*(NW?5.5:7.2),ly+10,NW?6:8,10)}txt("0",lx+10,ly+(NW?36:40),{s:10,mono:1,col:C.mute});txt("1 (꿀 바로 옆)",lx+(NW?122:160),ly+(NW?36:40),{a:"right",s:10,col:C.sum})}
  if(si===3){[[START,"출발"],[GAP,"구멍"]].forEach(([p,n])=>{const s=pr(...p),v=snap.V[idx(...p)];c.beginPath();c.arc(s[0],s[1],8,0,7);c.strokeStyle=C.ink;c.lineWidth=2;c.stroke();badge(`${n} ${f3(v)}`,s[0],s[1]-22,{s:NARROW()?11:12,col:C.sum})})}}

/* ---------- 5 Q-러닝: 화살표 밭 ---------- */
const S5=[[0,1],[1,2],[3,4],[5,6],[6,7]];
function s5(si,f,T){const pr=cam({T});axesR(pr,{al:.8});webWall(pr,.6);honey(pr,HONEY,{T});
  if(si===0){lattice(pr,.4);note([["새 값 = 옛 값 + 0.5 ×"],["  (보상 + 0.95 × 다음 최고값 − 옛 값)",C.sum]],10,10,{mono:1});return}
  const [a,b]=S5[si],j=f<.5?a:b,snap=SN[j];arrows(pr,snap);
  const nz=snap.V.filter(v=>v!==0).length;badge(`학습 ${snap.ep}회 · 고친 자리 ${nz}곳`,W/2,H-16,{s:NARROW()?11:13,col:snap.V.some(v=>v>.5)?C.sum:C.mute});
  if(si===4)trail(pr,PA.learned,C.sum,ease(f*1.2),{lw:3})}

/* ---------- 6 탐험 — 두 가지 만약 ---------- */
/* Genspark 만약 카드(images/if_*.webp)가 있으면 오른쪽 아래에 작게 띄운다 (빌드 때 있는 것만 IFIMG에 들어옴) */
const IFI=IFIMG.map(n=>{if(!n)return null;const im=new Image();im.src="images/"+n+".webp";return im});
function ifCard(si){const im=IFI[si<=1?0:si<=3?1:2];if(!im||!im.complete||!im.naturalWidth)return;const w=Math.min(W*.3,220),h=w*9/16,x=W-w-12,y=H-h-34;c.drawImage(im,x,y,w,h);c.strokeStyle=C.ink;c.lineWidth=2;c.strokeRect(x,y,w,h)}
function s6(si,f,T){const NW=NARROW();try{s6b(si,f,T,NW)}finally{if(!NW)ifCard(si)}}
function s6b(si,f,T,NW){
  if(si<=1){const ec=D.key.eps_compare,m=chart(12,12,W-24,H-24,{xr:[-.5,2.5],yr:[-1.4,1.1],xt:[],yt:[-1,-.5,0,.5,1],title:"만약 A · 꿀 하나뿐 — 학습 중 마지막 100회 평균 누적 보상",yf:v=>v.toFixed(1)});
    const z=m.Y(0);c.strokeStyle=C.ink;c.lineWidth=1;c.beginPath();c.moveTo(m.bx,z);c.lineTo(m.bx+m.bw,z);c.stroke();
    ec.forEach((e,i)=>{const k=si===0?ease(f*1.6-i*.25):1,x=m.X(i),bw=Math.min(90,m.bw/5),y=m.Y(e.last100_return*k),col=[C.sum,C.drop,C.plain][i];c.fillStyle=col;c.globalAlpha=.85;c.fillRect(x-bw/2,Math.min(y,z),bw,Math.abs(z-y));c.globalAlpha=1;
      txt(`ε ${e.eps}`,x,m.by+m.bh+14,{a:"center",s:12,w:800,mono:1,col});if(k>.95)txt(f3(e.last100_return),x,e.last100_return>=0?y-6:y+16,{a:"center",s:NW?12:14,w:800,mono:1,col})});
    if(si===1)note([["Q를 0에서 시작 + 걸음마다 −0.01"],["→ 안 가 본 길이 더 좋아 보여 저절로 탐험",C.sum]],m.bx+6,m.by+6,{});return}
  const pr=cam({T});axesR(pr,{al:.8});lattice(pr,.22);webWall(pr);honey(pr,HONEY,{T,label:NW?"큰 꿀":"큰 꿀 +1"});honey(pr,WB.decoy,{T,r:NW?5:7,col:C.cyan,label:NW?"작은 꿀":"작은 꿀 +0.2"});
  if(si===2)trail(pr,WB.paths.eps0,C.drop,ease(f*1.5),{lw:3});
  if(si===3){trail(pr,WB.paths.eps0,C.drop,1,{lw:3});note([["보통 초파리 (Q 0에서 시작)"],...WB.cases.filter(x=>x.q0===0).map(x=>[`ε ${x.eps} · 큰 꿀 ${pctS(x.big_honey_rate)}`,C.plain])],10,10,{mono:1})}
  if(si>=4){trail(pr,WB.paths.curious,C.sum,si===4?ease(f*1.3):1,{lw:3.2});note([["호기심 초파리 (Q 0.5에서 시작)",C.sum],[`큰 꿀 ${pctS(CUR_B.big_honey_rate)} · 처음 찾은 회차 평균 ${FOUND_B.toFixed(1)}`,C.ink]],10,10,{mono:1})}
  if(si===5)badge("탐험 = 무작위로 움직이기 + 모르는 곳에 기대 걸기",W/2,H-16,{s:NW?10:13,col:C.sum})}

/* ---------- 7 잘 배웠나? 학습 곡선 ---------- */
function s7(si,f,T){const NW=NARROW(),n=CUR.steps.length,sm=(a,w)=>a.map((_,i)=>mean(a.slice(Math.max(0,i-w+1),i+1)));
  if(si<=1){const ys=sm(CUR.steps,10),top=Math.ceil(Math.max(...ys)/20)*20,m=chart(12,12,W-24,H-24,{xr:[0,n],yr:[0,top],xt:[0,100,200,300,400,500,600],yt:[0,18,...Array.from({length:top/40},(_,i)=>40*(i+1)).filter(v=>v<=top)],title:"회차별 걸음 수 (시드 5개 평균, 10회 이동 평균)"});
    const k=si===0?ease(f*1.2):1,m2=Math.floor(n*k);pline(m,ys.slice(0,m2).map((_,i)=>i+1),ys.slice(0,m2),C.drop,2);
    c.save();c.setLineDash([5,4]);c.strokeStyle=C.sum;c.beginPath();c.moveTo(m.bx,m.Y(18));c.lineTo(m.bx+m.bw,m.Y(18));c.stroke();c.restore();txt("최단 18",m.bx+m.bw-4,m.Y(18)-6,{a:"right",s:11,w:800,col:C.sum});return}
  const ys=sm(CUR.success,20),m=chart(12,12,W-24,H-24,{xr:[0,n],yr:[0,1.05],xt:[0,100,200,300,400,500,600],yt:[0,.5,.9,1],title:"회차별 꿀 도착 비율 (시드 5개 평균, 20회 이동 평균)",yf:v=>pctS(v)});
  pline(m,ys.map((_,i)=>i+1),ys,C.sum,2.2);
  const fh=mean(KEY_.first_honey_episode),c9=KEY_.first_90pct_episode_mean;
  [[fh,`처음 꿀 · 평균 ${fh.toFixed(0)}회`,C.drop],[c9,`90% 넘김 · 평균 ${Math.round(c9)}회`,C.sum]].forEach(([x,l,col],i)=>{if(si===2&&i===1&&f<.4)return;c.save();c.setLineDash([4,4]);c.strokeStyle=col;c.beginPath();c.moveTo(m.X(x),m.by);c.lineTo(m.X(x),m.by+m.bh);c.stroke();c.restore();txt(l,m.X(x)+5,m.by+16+i*16,{s:NW?10:12,w:800,col})})}

/* ---------- 8 연표 ---------- */
const HIST=[[1957,"벨만","동적 계획법 · 벨만 식"],[1988,"서튼","시간차 학습(TD)"],[1989,"왓킨스","Q-러닝 (박사논문)"],[1992,"왓킨스·다얀","Q-러닝이 맞는 값에 닿음을 보임"],[1998,"서튼·바르토","강화학습 교과서"]];
function s8(si,f,T){const NW=NARROW(),x0=40,x1=W-40,y=H*.5,X=yr=>x0+(yr-1950)/(2005-1950)*(x1-x0);c.strokeStyle=C.ink;c.lineWidth=2;c.beginPath();c.moveTo(x0,y);c.lineTo(x1,y);c.stroke();
  const show=si===0?2:si===1?5:5;HIST.slice(0,show).forEach(([yr,who,what],i)=>{const k=ease(f*2-i*.3+(si>0?1:0)),xx=X(yr),up=i%2===0,yy=up?y-40-((i>>1)%2)*44:y+40+((i>>1)%2)*44;if(k<=0)return;
    c.globalAlpha=k;c.strokeStyle=C.mute;c.lineWidth=1;c.beginPath();c.moveTo(xx,y);c.lineTo(xx,yy+(up?8:-14));c.stroke();c.beginPath();c.arc(xx,y,6,0,7);c.fillStyle=C.sum;c.fill();
    txt(String(yr),xx,yy-(up?8:-4),{a:"center",s:NW?11:14,w:800,mono:1,col:C.sum});txt(who,xx,yy+(up?8:20),{a:"center",s:NW?10:12,w:800});if(!NW)txt(what,xx,yy+(up?22:34),{a:"center",s:11,col:C.mute});c.globalAlpha=1});
  if(si===2){const xx=X(2026);c.beginPath();c.arc(xx,y,7,0,7);c.fillStyle=C.drop;c.fill();badge("오늘 · 초파리의 주판",xx-10,y+40,{s:NW?10:12,col:C.drop})}}

/* ---------- 9 코드와 결과 ---------- */
function s9(si,f,T){const NW=NARROW(),rows=[["무작위 비행",`${KEY_.random_steps}걸음`,`꿀 ${pctS(KEY_.random_success)} · 거미줄 ${pctS(KEY_.random_web)}`,C.mute],
    ["학습 뒤 (ε 0으로 시험)",`${KEY_.learned_steps}걸음`,`꿀 ${pctS(KEY_.learned_success)} · 최단 18`,C.sum],
    ["처음 꿀 · 90% 넘김",`${mean(KEY_.first_honey_episode).toFixed(0)}회 · ${Math.round(KEY_.first_90pct_episode_mean)}회`,"시드 5개 평균",C.drop],
    ["만약 A · ε 0 / 0.1 / 0.5",D.key.eps_compare.map(e=>e.last100_return.toFixed(2)).join(" / "),"학습 중 마지막 100회",C.drop],
    ["만약 B · 보통 초파리","큰 꿀 0%","ε 0 · 0.1 · 0.5 모두",C.plain],
    ["만약 B · 호기심 초파리",`큰 꿀 ${pctS(CUR_B.big_honey_rate)}`,`처음 찾은 회차 평균 ${FOUND_B.toFixed(1)}`,C.sum]];
  const n=si===0?2:si===1?4:6,rh=Math.min(NW?40:46,(H-30)/rows.length);rows.slice(0,n).forEach(([a,b,cc,col],i)=>{const y=14+i*rh,k=ease(f*3-i*.3+(i<n-2?3:0));c.globalAlpha=k;panel(12,y,W-24,rh-6);c.fillStyle=col;c.fillRect(12,y,5,rh-6);
    txt(a,26,y+(NW?16:19),{s:NW?11:13,w:800});txt(cc,26,y+(NW?30:35),{s:NW?9:11,col:C.mute});txt(b,W-24,y+(rh-6)/2+5,{a:"right",s:NW?13:17,w:800,mono:1,col:col===C.mute?C.ink:col});c.globalAlpha=1})}

/* ---------- 10 정리와 대가 ---------- */
function s10(si,f,T){const NW=NARROW();if(si<=1){const half=W>=640,w2=half?W/2:W;
    [[PA.first,C.off,"처음 비행",1],[PA.learned,C.sum,"학습 뒤",0]].forEach(([p,col,lab,ex],i)=>{if(!half&&i!==(si===0?0:1))return;const cx=half?w2*i+w2/2:W/2,pr=cam({T,cx,w:w2,zoom:half?.95:1});axesR(pr,{noFace:half,al:.7});lattice(pr,.15);webWall(pr,.8);honey(pr,HONEY,{T});trail(pr,p,col,si===0&&i===1?ease(f*1.3):1,{endX:ex,lw:3});
      badge(`${lab} · ${p.length-1}걸음`,cx,H-16,{s:NW?11:13,col:col===C.off?C.mute:col})});return}
  const pr=cam({T});worldBase(pr,T,{latAl:.15});trail(pr,PA.learned,C.sum,1,{lw:3});
  if(si===2)chips(KEY(),10);
  if(si===3)note([["대가 1 · 꿀을 처음 맛보기까지 평균 "+mean(KEY_.first_honey_episode).toFixed(0)+"회",C.plain],["대가 2 · 작은 꿀 하나가 배우는 길을 바꿈",C.plain]],10,10);
  if(si===4)badge("정답 대신 꿀 한 방울로도 길을 배워요",W/2,H-16,{s:NW?11:14,col:C.sum})}

const S=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];
