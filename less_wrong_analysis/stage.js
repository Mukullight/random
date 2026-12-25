/* Moves the figures. Everything can be read without it. */
{
const root=document.documentElement, $=(q,e=document)=>e.querySelector(q), $$=(q,e=document)=>[...e.querySelectorAll(q)];
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const calm=matchMedia('(prefers-reduced-motion:reduce)');
const store={get(k){try{return localStorage.getItem(k)}catch{return null}},set(k,v){try{localStorage.setItem(k,v)}catch{}}};
let still=calm.matches||store.get('still')==='1';

/* ----- drawing the stage ----- */
// Paved floors in one point perspective. The lines to the vanishing point are the orthogonals.
for(const f of $$('.floor')){
  const W=1600,H=500,vx=800,vy=-190,n=40,rows=7; f.setAttribute('viewBox',`0 0 ${W} ${H}`); f.setAttribute('preserveAspectRatio','none');
  const span=14000, x0=vx-span/2, y=k=>k<=0?H:vy+(H-vy)/(1+k*.2), at=(i,yy)=>vx+(x0+i*span/n-vx)*(yy-vy)/(H-vy); let s='';
  for(let r=0;r<rows;r++)for(let i=0;i<n;i++)if((i+r)%2){const a=y(r),b=Math.max(0,y(r+1)); s+=`<path class="tile" d="M${at(i,a)} ${a}L${at(i+1,a)} ${a}L${at(i+1,b)} ${b}L${at(i,b)} ${b}z"/>`}
  for(let i=0;i<=n;i++){const t=Math.max(0,y(rows)); s+=`<line pathLength="1" x1="${at(i,t)}" y1="${t}" x2="${at(i,H)}" y2="${H}"/>`}
  for(let r=1;r<=rows;r++){const t=Math.max(0,y(r)); s+=`<line pathLength="1" x1="0" x2="${W}" y1="${t}" y2="${t}"/>`}
  f.innerHTML=s;
}
if($('#rays')){ let s=''; for(let i=0;i<24;i++){const a=i*Math.PI/12,p=(r,b)=>`${(100+r*Math.cos(b)).toFixed(1)} ${(100+r*Math.sin(b)).toFixed(1)}`; s+=i%2?`<path d="M${p(48,a-.07)}Q${p(64,a+.1)} ${p(76,a-.04)}T${p(92,a)}Q${p(76,a+.12)} ${p(62,a+.12)}T${p(48,a+.07)}z"/>`:`<path d="M${p(48,a-.12)}L${p(98,a)}L${p(48,a+.12)}z"/>`} $('#rays').innerHTML=s }
if($('#halo')){ let s='<circle cx="150" cy="128" r="124" fill="#f0bd3c"/>'; for(let i=0;i<72;i++){const a=i*Math.PI/36; s+=`<path d="M${150+(i%2?70:84)*Math.cos(a)} ${128+(i%2?70:84)*Math.sin(a)}L${150+116*Math.cos(a)} ${128+116*Math.sin(a)}"/>`} $('#halo').innerHTML=s+'<circle cx="150" cy="128" r="119" fill="none"/>' }
if($('.stars')){ let r=7; const rnd=()=>(r=r*16807%2147483647)/2147483647; let s=''; for(let i=0;i<90;i++){const x=(i%15+.5+(rnd()-.5)*.5)*107,y=((i/15|0)+.5+(rnd()-.5)*.6)*150,R=5+rnd()*7; let d=''; for(let k=0;k<16;k++){const a=k*Math.PI/8,q=k%2?R*.34:R; d+=(k?'L':'M')+(x+q*Math.cos(a)).toFixed(1)+' '+(y+q*Math.sin(a)).toFixed(1)} s+=`<path ${i%4?'':'class="t" style="--d:-'+(rnd()*3).toFixed(1)+'s" '}d="${d}z"/>`} $('.stars').innerHTML=s }
// The tree of possible games grows as you read.
if($('.tree')){ let r=11; const rnd=()=>(r=r*16807%2147483647)/2147483647; let s=''; (function grow(x,y,a,l,d){ if(d>6)return; const X=x+l*Math.cos(a),Y=y+l*Math.sin(a); s+=`<path pathLength="1" style="--s:${(.04+d*.09+rnd()*.05).toFixed(2)}" stroke-width="${7-d}" d="M${x.toFixed(0)} ${y.toFixed(0)}L${X.toFixed(0)} ${Y.toFixed(0)}"/>`; const k=d<2?3:d<5?2+(rnd()>.55):2; for(let i=0;i<k;i++)grow(X,Y,a+(i-(k-1)/2)*(.62-d*.045)+(rnd()-.5)*.16,l*(.74+rnd()*.12),d+1) })(430,560,-1.35,150,0); $('.tree').innerHTML=s }
if($('#line')){ const l=$('#line'); l.append(...[...l.children].map(n=>n.cloneNode(true))) }

/* ----- the pebble sorters ----- */
if($('#heap')){ const heap=$('#heap'),verdict=$('#verdict'),field=$('#field'),NS='http://www.w3.org/2000/svg',tones=['#b9c0c4','#8f999f','#d8d3c4','#a79c8b','#c9ced0','#7f8a86']; let n=23;
  const right=k=>{if(k<2)return false;for(let i=2;i*i<=k;i++)if(k%i===0)return false;return true};
  function draw(){
    while(heap.children.length<n){const e=document.createElementNS(NS,'ellipse'),i=heap.children.length; e.setAttribute('fill',tones[i*7%6]); heap.append(e)}
    while(heap.children.length>n)heap.lastChild.remove();
    let base=1; while(base*(base+1)/2<n)base++;
    const w=Math.min(34,430/base),h=w*.74,ok=right(n); let row=0,left=base,c=0;
    [...heap.children].forEach((e,i)=>{ if(c===left){row++;left--;c=0} const x=230+(c-(left-1)/2)*w+((i*37)%7-3)*.5,y=222-h/2-row*h*.86; c++;
      e.setAttribute('cx',x);e.setAttribute('cy',y);e.setAttribute('rx',w*.52);e.setAttribute('ry',h*.54);
      e.style.translate=ok?'0 0':`${((i*53)%90-45)*1.3}px ${Math.min(0,222-h/2-y)+((i*29)%9)*-1+(222-h/2-y)*.72}px`; });
    verdict.textContent=`${n} ${n===1?'pebble':'pebbles'}. ${ok?'Right heap, keep it.':'Wrong heap, scatter it!'}`; field.classList.toggle('cheer',ok) }
  $('#more').onclick=()=>{n=Math.min(120,n+1);draw()}; $('#less').onclick=()=>{n=Math.max(1,n-1);draw()}; draw() }

/* ----- acts, cues and voices ----- */
const acts=$$('[data-act]').map(el=>({el,scene:$('.scene',el)||el,peek:parseFloat(getComputedStyle(el).getPropertyValue('--peek'))||0,last:''}));
const onstage=new IntersectionObserver(es=>{for(const e of es)e.target.classList.toggle('on',e.isIntersecting)},{rootMargin:'8% 0px'});
acts.forEach(a=>onstage.observe(a.el));

const quiet=new Map();
function speak(line){
  const act=line.closest('[data-act]'),who=act&&$(`[data-who="${line.dataset.by}"]`,act); line.classList.add('said'); if(!who||still)return;
  $$('.talking',act).forEach(t=>t.classList.remove('talking')); who.classList.add('talking'); clearTimeout(quiet.get(act));
  quiet.set(act,setTimeout(()=>who.classList.remove('talking'),900+$('span',line).textContent.length*52));
}
const centre=new IntersectionObserver(es=>{for(const e of es){ if(!e.isIntersecting)continue; const t=e.target; if(t.dataset.by)speak(t); const s=t.closest('.act')?.querySelector('.scene'); if(s)s.dataset.cue=t.dataset.cue||'' }},{rootMargin:'-30% 0px -34%'});
$$('.act .say,.act .card').forEach(e=>centre.observe(e));
const near=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting||e.boundingClientRect.top<0)e.target.classList.add('said')},{rootMargin:'0px 0px -14%'});
$$('.say').forEach(e=>near.observe(e));

// The two at the top take turns for as long as you watch them.
if($('.open')){ const lines=$$('.open .say'); let i=0; const turn=()=>{ if($('.open').classList.contains('on')&&!still)speak(lines[i++%2]); setTimeout(turn,i%2?3400:4600) }; lines.forEach(l=>l.classList.add('said')); setTimeout(turn,700) }

/* ----- the stage moves on twelves, like cut-outs shot frame by frame ----- */
// Behind the title the figures only peek in from the sides. They walk on once you scroll.
const made=$('#made'),owed=$('#owed');
function place(){ const vh=innerHeight;
  for(const a of acts){ if(a.scene===a.el)continue; const r=a.el.getBoundingClientRect(); if(r.bottom<-vh*.5||r.top>vh*1.2)continue;
    const p=still?.95:clamp(-r.top/(r.height-vh)), walk=still?+(-r.top>vh*.6):clamp((-r.top-vh*.3)/(vh*.5)), peek=a.peek*(still?1:1-(1-clamp((performance.now()-born-200)/900))**2);
    const i=Math.max(peek,1-(1-walk)**2), k=p.toFixed(3)+i.toFixed(3); if(k===a.last)continue; a.last=k;
    a.scene.style.setProperty('--p',p.toFixed(3)); a.scene.style.setProperty('--in',i.toFixed(3));
    if('count' in a.el.dataset){const n=Math.floor(p*p*9400); made.textContent=n.toLocaleString('en-US'); owed.textContent='$'+(n*1e6).toLocaleString('en-US')} } }
const born=performance.now();
let last=0,rolling=false,then=0,rest=0;
function frame(t){ if(rolling){ rest+=Math.min(64,t-then)*.075; const d=Math.floor(rest); if(d){scrollBy(0,d);rest-=d} if(innerHeight+scrollY>=root.scrollHeight-2)roll(false) } then=t; if(t-last>=80){last=t;place()} requestAnimationFrame(frame) }
requestAnimationFrame(frame); place();

/* ----- controls ----- */
// The strip gets out of the way while you read down and comes back when you scroll up.
{ const bar=$('.bar'); let was=scrollY; addEventListener('scroll',()=>{const d=scrollY-was; if(Math.abs(d)<6)return; bar.classList.toggle('away',d>0&&scrollY>200&&!rolling); was=scrollY},{passive:true}) }
const rollB=$('#roll'),stillB=$('#still');
function roll(on){rolling=on;$('.bar').classList.remove('away');rollB.textContent=on?'Stop':'Roll';rollB.setAttribute('aria-pressed',on)}
function hold(on){still=on;root.classList.toggle('still',on);stillB.textContent=on?'Let them move':'Hold still';stillB.setAttribute('aria-pressed',on);if(on){$$('.talking').forEach(t=>t.classList.remove('talking'));roll(false)}acts.forEach(a=>a.last='');place()}
rollB.onclick=()=>roll(!rolling); stillB.onclick=()=>{hold(!still);store.set('still',still?'1':'0')};
for(const e of ['wheel','touchstart'])addEventListener(e,()=>rolling&&roll(false),{passive:true});
addEventListener('keydown',e=>{if(rolling&&e.target!==rollB)roll(false)});
hold(still);
}
