const NS='http://www.w3.org/2000/svg', $=s=>document.querySelector(s), tip=$('#tip');
const el=(t,a={},p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p&&p.append(e);return e};
const h=(t,txt,p,c)=>{const e=document.createElement(t);if(txt!=null)e.textContent=txt;if(c)e.className=c;p&&p.append(e);return e};
const css=v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim();
const f2=x=>{const t=Math.abs(x).toFixed(2);return(x<0&&t!=='0.00'?'\u2212':'')+t};
function showTip(x,y,title,rows){tip.replaceChildren();h('span',title,tip);
  for(const r of rows){const d=h('div',null,tip);if(r.color){const k=h('i',null,d);k.style.background=`var(${r.color})`}h('b',r.value,d);d.append(' ');h('span',r.name,d)}
  const b=tip.getBoundingClientRect(),W=innerWidth;tip.style.left=Math.max(8,Math.min(x+16,W-b.width-8))+'px';tip.style.top=Math.max(8,y-b.height-14<8?y+20:y-b.height-14)+'px';tip.style.visibility='visible'}
const hideTip=()=>tip.style.visibility='hidden';addEventListener('scroll',hideTip,{passive:true});
function hover(node,title,rows){node.classList.add('hit');node.tabIndex=0;node.setAttribute('aria-label',title+': '+rows.map(r=>r.name+' '+r.value).join(', '));
  node.addEventListener('pointermove',e=>showTip(e.clientX,e.clientY,title,rows));node.addEventListener('pointerleave',hideTip);
  node.addEventListener('focus',()=>{const b=node.getBoundingClientRect();showTip(b.left+b.width/2,b.top,title,rows)});node.addEventListener('blur',hideTip)}
const redraw=[];function live(box,draw){let w=0;const go=()=>{w=box.clientWidth;draw(w)};redraw.push(go);new ResizeObserver(()=>{if(box.clientWidth!==w)go()}).observe(box)}
matchMedia('(prefers-color-scheme:dark)').addEventListener('change',()=>redraw.forEach(f=>f()));
function ticks(a,b,n){const s=(b-a)/n,p=10**Math.floor(Math.log10(s)),m=[1,2,2.5,5,10].find(k=>k*p>=s)*p,o=[];for(let v=Math.ceil(a/m-1e-9)*m;v<=b+1e-9;v+=m)o.push(+v.toFixed(6));return o}
function numbers(box,head,rows){const d=h('details',null,box);h('summary','Show the numbers',d);const s=h('div',null,d,'scroll'),t=h('table',null,s),r=h('tr',null,h('thead',null,t));head.forEach((x,i)=>h('th',x,r,i?'n':''));const b=h('tbody',null,t);for(const q of rows){const r=h('tr',null,b);q.forEach((x,i)=>h('td',x,r,i?'n':''))}}

/* o: x[], series[{name,color,y[],width}], xlab, ylab, ref{y,label}, H, xfmt, yr[lo,hi], xname, ends */
function lines(sel,o){const box=typeof sel==='string'?$(sel):sel;box.replaceChildren();
  if(o.series.length>1){const l=h('div',null,box,'legend');for(const s of o.series){const e=h('span',null,l),k=h('i',null,e);k.style.background=`var(${s.color})`;e.append(s.name)}}
  const wrap=h('div',null,box);if(o.table!==false)numbers(box,[o.xlab,...o.series.map(s=>s.name)],o.x.map((x,i)=>[o.xfmt?o.xfmt(x):x,...o.series.map(s=>s.y[i]==null?'':f2(s.y[i]))]));
  live(wrap,w=>{wrap.replaceChildren();const H=o.H||260,m={l:46,r:12,t:26,b:42},all=o.series.flatMap(s=>s.y).concat(o.ref?[o.ref.y]:[]),lo=o.yr?o.yr[0]:Math.min(0,...all),hi=o.yr?o.yr[1]:Math.max(...all)*1.05,x0=o.x[0],x1=o.x.at(-1);
    const X=v=>m.l+(v-x0)/(x1-x0)*(w-m.l-m.r),Y=v=>H-m.b-(v-lo)/(hi-lo)*(H-m.t-m.b),g=el('svg',{viewBox:`0 0 ${w} ${H}`,height:H,class:'plot',tabindex:0,role:'img','aria-label':o.alt||o.ylab},wrap);
    for(const t of ticks(lo,hi,4)){el('line',{x1:m.l,x2:w-m.r,y1:Y(t),y2:Y(t),class:Math.abs(t)<1e-9?'axis':'grid'},g);el('text',{x:m.l-8,y:Y(t)+4,'text-anchor':'end'},g).textContent=String(t).replace('-','\u2212')}
    for(const t of ticks(x0,x1,Math.min(8,w/80)))el('text',{x:X(t),y:H-m.b+18,'text-anchor':'middle'},g).textContent=o.xfmt?o.xfmt(t):String(t).replace('-','\u2212');
    el('text',{x:m.l+(w-m.l-m.r)/2,y:H-4,'text-anchor':'middle'},g).textContent=o.xlab;el('text',{x:0,y:12},g).textContent=o.ylab;
    if(o.ref){el('line',{x1:m.l,x2:w-m.r,y1:Y(o.ref.y),y2:Y(o.ref.y),class:'ref'},g);el('text',{x:w-m.r,y:Y(o.ref.y)-6,'text-anchor':'end'},g).textContent=o.ref.label}
    for(const s of o.series){let d='';s.y.forEach((v,i)=>{if(v!=null)d+=(d?'L':'M')+X(o.x[i]).toFixed(1)+','+Y(Math.max(lo,Math.min(hi,v))).toFixed(1)});el('path',{d,fill:'none',stroke:`var(${s.color})`,'stroke-width':s.width||2,'stroke-linejoin':'round','stroke-linecap':'round'},g)}
    const hair=el('line',{y1:m.t,y2:H-m.b,class:'hair',visibility:'hidden'},g);let k=0;
    const at=(i,cx,cy)=>{k=i;const px=X(o.x[i]);hair.setAttribute('x1',px);hair.setAttribute('x2',px);hair.setAttribute('visibility','visible');const b=g.getBoundingClientRect();showTip(cx??b.left+px,cy??b.top+40,(o.xname||(v=>v))(o.x[i]),o.series.filter(s=>s.y[i]!=null).map(s=>({name:s.name,value:f2(s.y[i])+(o.unit||''),color:s.color})))};
    const off=()=>{hair.setAttribute('visibility','hidden');hideTip()};
    g.addEventListener('pointermove',e=>{const v=x0+(e.clientX-g.getBoundingClientRect().left-m.l)/(w-m.l-m.r)*(x1-x0);let i=0;o.x.forEach((q,j)=>{if(Math.abs(q-v)<Math.abs(o.x[i]-v))i=j});at(i,e.clientX,e.clientY)});
    g.addEventListener('pointerleave',off);g.addEventListener('blur',off);g.addEventListener('focus',()=>g.matches(':focus-visible')&&at(k));
    g.addEventListener('keydown',e=>{const s={ArrowRight:1,ArrowLeft:-1}[e.key];if(s){e.preventDefault();at(Math.max(0,Math.min(o.x.length-1,k+s)))}})})}

/* rows [{name,v,note}] : horizontal bars, one hue */
function bars(sel,rows,o){const box=$(sel);box.replaceChildren();const wrap=h('div',null,box);
  live(wrap,w=>{wrap.replaceChildren();const nar=w<560,L=nar?0:o.L||200,rh=nar?48:32,H=rows.length*rh+6,mx=Math.max(...rows.map(r=>r.v)),g=el('svg',{viewBox:`0 0 ${w} ${H}`,height:H,role:'img','aria-label':o.alt},wrap);
    rows.forEach((r,i)=>{const y=i*rh+(nar?22:6),W=Math.max(3,(w-L-60)*r.v/mx),e=el('g',{},g);el('text',{x:nar?0:L-12,y:nar?y-6:y+14,'text-anchor':nar?'start':'end',class:'strong'},e).textContent=r.name;
      el('path',{d:`M${L},${y}h${W-4}q4,0 4,4v12q0,4 -4,4h${4-W}z`,fill:`var(${o.color||'--s1'})`},e);el('text',{x:L+W+8,y:y+14},e).textContent=o.fmt(r.v);el('rect',{x:0,y:i*rh,width:w,height:rh,fill:'transparent'},e);hover(e,r.name,[{value:o.fmt(r.v),name:o.unit||''},...(r.more||[])])})})}

function blend(a,b,t){const p=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),x=p(a),y=p(b);return x.map((v,i)=>Math.round(v+(y[i]-v)*t))}
const lum=c=>{const q=c.map(v=>(v/=255)<=.04045?v/12.92:((v+.055)/1.055)**2.4);return .2126*q[0]+.7152*q[1]+.0722*q[2]};
const hex=v=>{const c=css(v);return c.length===4?'#'+[...c.slice(1)].map(x=>x+x).join(''):c};
function tint(td,v,max){const c=blend(hex('--card'),hex(v<0?'--neg':'--s1'),Math.min(1,Math.abs(v)/max)),L=lum(c);td.style.background=`rgb(${c})`;td.style.color=(1.05/(L+.05))>((L+.05)/.0597)?'#fff':'#191919'}
/* heat: head[], rows[{name,cells[{v,rows}]}] */
function heat(sel,head,rows,max,o={}){const box=$(sel);const go=()=>{box.replaceChildren();const s=h('div',null,box,'scroll'),t=h('table',null,s,'heat'),r=h('tr',null,h('thead',null,t));head.forEach(x=>h('th',x,r));const b=h('tbody',null,t);
  for(const q of rows){const tr=h('tr',null,b),th=h('th',q.name,tr);if(q.full)th.title=q.full;for(const c of q.cells){const td=h('td',c.text??f2(c.v),tr,'c');tint(td,c.v,max);if(c.bold)td.style.fontWeight=650;hover(td,c.title,c.rows||[{value:f2(c.v),name:o.unit||''}])}}};go();redraw.push(go)}
/* dumbbell rows [{name,a,b}] */
function dumb(sel,rows,o){const box=$(sel);box.replaceChildren();const l=h('div',null,box,'legend');[[o.A,'--s1'],[o.B,'--s2']].forEach(([n,c])=>{const e=h('span',null,l),k=h('i',null,e,'dot');k.style.background=`var(${c})`;e.append(n)});const wrap=h('div',null,box);
  numbers(box,['Region',o.A,o.B],rows.map(r=>[r.name,f2(r.a),f2(r.b)]));
  live(wrap,w=>{wrap.replaceChildren();const L=w<560?92:210,rh=30,H=rows.length*rh+44,all=rows.flatMap(r=>[r.a,r.b]),lo=Math.min(0,...all)-.03,hi=Math.max(...all)+.03,X=v=>L+(v-lo)/(hi-lo)*(w-L-14),g=el('svg',{viewBox:`0 0 ${w} ${H}`,height:H,role:'img','aria-label':o.alt},wrap);
    for(const t of ticks(lo,hi,w<560?3:6)){el('line',{x1:X(t),x2:X(t),y1:0,y2:H-40,class:Math.abs(t)<1e-9?'axis':'grid'},g);el('text',{x:X(t),y:H-22,'text-anchor':'middle'},g).textContent=String(t).replace('-','\u2212')}
    el('text',{x:L+(w-L)/2,y:H-3,'text-anchor':'middle'},g).textContent=o.xlab;
    rows.forEach((r,i)=>{const y=i*rh+15,e=el('g',{},g);el('text',{x:L-12,y:y+4,'text-anchor':'end',class:'strong'},e).textContent=w<560?r.short:r.name;el('line',{x1:X(r.a),x2:X(r.b),y1:y,y2:y,stroke:'var(--quiet)','stroke-width':2},e);
      for(const [v,c] of [[r.b,'--s2'],[r.a,'--s1']])el('circle',{cx:X(v),cy:y,r:6,fill:`var(${c})`,stroke:'var(--card)','stroke-width':2},e);el('rect',{x:0,y:y-15,width:w,height:rh,fill:'transparent'},e);hover(e,r.name,[{value:f2(r.a),name:o.A,color:'--s1'},{value:f2(r.b),name:o.B,color:'--s2'}])})})}
