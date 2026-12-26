const D=JSON.parse($('#data').textContent),U=['UTS01','UTS02','UTS03'],UC={UTS01:'--s1',UTS02:'--s2',UTS03:'--s3'};
const REG={AC:'Auditory cortex',Broca:"Broca\u2019s area",sPMv:'Speech motor area',M1M:'Mouth (movement)',S1M:'Mouth (touch)',M1H:'Hand (movement)',S1H:'Hand (touch)',FEF:'Eye movement area',EBA:'Body area',FFA:'Face area',OFA:'Face area (occipital)',PPA:'Place area',RSC:'Place area (retrosplenial)',TOS:'Place area (occipital)'};
const RUN={smoke:'Story',"AttendFemaleSpeaker":'Two voices, follow her',"AttendMaleSpeaker":'Two voices, follow him',ImaginedSpeech:'Imagined stories',laluna:'La Luna',partlycloudy:'Partly Cloudy',presto:'Presto',sintel:'Sintel'};

/* words */
const TN={'perceived_speech/wheretheressmoke':'Where There\u2019s Smoke (heard)','perceived_multispeaker/attend-F':'Two voices: her story','perceived_multispeaker/attend-M':'Two voices: his story','perceived_movie/laluna':'La Luna (description)','perceived_movie/partlycloudy':'Partly Cloudy (description)','perceived_movie/presto':'Presto (description)','imagined_speech/alpha':'Imagined: alpha','imagined_speech/bravo':'Imagined: bravo','imagined_speech/charlie':'Imagined: charlie','imagined_speech/delta':'Imagined: delta','imagined_speech/echo':'Imagined: echo'};
bars('#words',Object.keys(TN).map(k=>{const t=D.transcripts[k];return{name:TN[k],v:t.words,more:[{value:t.unique.toLocaleString('en'),name:'different words'},{value:t.wps.toFixed(1),name:'words a second'},{value:Math.floor(t.seconds/60)+' min '+Math.round(t.seconds%60)+' s',name:'long'}]}}),{fmt:v=>v.toLocaleString('en'),unit:'words',L:230,alt:'Words in each transcript'});
numbers($('#words'),['Transcript','Words','Different words','Words a second','Seconds'],Object.keys(TN).map(k=>{const t=D.transcripts[k];return[TN[k],t.words,t.unique,t.wps.toFixed(2),t.seconds]}));

/* raw scans */
for(const u of U){const f=h('figure',null,$('#brains')),a=h('img',null,f);a.src=D.brains[u].mean;a.alt=`Three horizontal slices of the average raw scan of ${u}`;const b=h('img',null,f);b.src=D.brains[u].tsnr;b.alt=`Signal stability in the same slices of ${u}`;b.style.marginTop='4px';h('figcaption',u,f)}
const runs=['AttendFemaleSpeaker','AttendMaleSpeaker','ImaginedSpeech','laluna','partlycloudy','presto','sintel'],rk=(u,r)=>D.raw[`sub-${u}_ses-1_task-${r}`];
heat('#tsnr',['',...U],runs.map(r=>({name:RUN[r],cells:U.map(u=>{const q=rk(u,r);return{v:q.tsnr_median,text:Math.round(q.tsnr_median),title:`${u}, ${RUN[r]}`,rows:[{value:q.tsnr_median.toFixed(1),name:'median signal-to-noise over time'}]}})})),110);
heat('#fdt',['',...U],runs.map(r=>({name:RUN[r],cells:U.map(u=>{const q=rk(u,r);return{v:q.fd_mean,title:`${u}, ${RUN[r]}`,rows:[{value:f2(q.fd_mean)+' mm',name:'average movement between scans'},{value:f2(q.fd_max)+' mm',name:'largest'},{value:q.fd_over_half,name:`of ${q.shape[3]} scans above 0.5 mm`}]}})})),.35);
const sU=$('#mu'),sR=$('#mr');U.forEach(u=>h('option',u,sU));runs.forEach(r=>{h('option',RUN[r],sR).value=r});sR.value='ImaginedSpeech';
const FDMAX=Math.ceil(Math.max(...Object.values(D.raw).map(q=>q.fd_max))*2)/2;
const drawFD=()=>{const q=rk(sU.value,sR.value);lines('#fd',{x:q.fd.map((_,i)=>i*2/60),series:[{name:'Movement since the previous scan',y:q.fd,color:'--s1',width:1.5}],xlab:'Minutes into the scan',ylab:'Millimetres',unit:' mm',yr:[0,Math.max(1,Math.min(FDMAX,Math.ceil(q.fd_max*2)/2))],xfmt:v=>+(+v).toFixed(2)+'',xname:v=>(+v).toFixed(1)+' min',ref:{y:.5,label:'0.5 mm, a common warning line'},H:230,alt:'Head movement over the scan'})};sU.onchange=sR.onchange=drawFD;drawFD();

/* story */
lines('#lag',{x:Array.from({length:27},(_,i)=>i-6),series:U.map(u=>({name:u,y:D.story[u].lag.AC,color:UC[u]})),xlab:'Seconds from word to brain signal',ylab:'Correlation with word rate',xname:v=>v+' s after the words',alt:'Correlation of auditory cortex with word rate at different delays',H:290});
const sS=$('#su');U.forEach(u=>h('option',u,sS));const drawTC=()=>{const s=D.story[sS.value];lines('#tc',{x:s.ac.map((_,i)=>(s.first_s+1+2*i)/60),series:[{name:'Auditory cortex',y:s.ac,color:'--s1'},{name:'Expected from the words',y:s.pred,color:'--s2',width:1.75}],xlab:'Minutes into the story',ylab:'Standard deviations from average',yr:[-4,4],xfmt:v=>+(+v).toFixed(2)+'',xname:v=>(+v).toFixed(1)+' min',H:280,alt:'Auditory cortex and word rate through the story'})};sS.onchange=drawTC;drawTC();
for(const u of U){const m=D.maps[u],f=h('figure',null,$('#maps'));h('figcaption',`${u}: left half of the brain on the left, right half on the right`,f);const w=h('div',null,f,'map'),i=h('img',null,w);i.src=m.src;i.width=m.w;i.height=m.h;i.alt=`Flattened cortex of ${u} coloured by how well each voxel follows the word rate`;const g=el('svg',{viewBox:`0 0 ${m.w} ${m.h}`,'aria-hidden':true},w);
  for(const k in m.outlines)for(const l of m.outlines[k]){el('path',{d:'M'+l.map(p=>p.join()).join('L')+'Z'},g);if(['AC','Broca','V1','EBA'].includes(k)){const xs=l.map(p=>p[0]),ys=l.map(p=>p[1]);el('text',{x:(Math.min(...xs)+Math.max(...xs))/2,y:Math.min(...ys)-6,style:`font-size:${m.w/62}px`},g).textContent=k}}}

/* shared timing */
const G=Object.keys(D.compare.isc),order=['AC','Broca','sPMv','M1M','S1M','M1H','S1H','FEF','EBA','FFA','OFA','PPA','RSC','TOS'].filter(k=>D.compare.rois.includes(k));
heat('#isc',['',...G,'Different recordings'],order.map(k=>({name:REG[k],cells:G.map(g=>{const q=D.compare.isc[g][k];return{v:q.mean,text:f2(q.mean)+(q.p<.01?' *':''),title:`${REG[k]}, ${g}`,rows:[{value:f2(q.mean),name:'average of the three pairs'},{value:q.pairs.map(f2).join(', '),name:'each pair'},{value:q.p<.001?'<0.001':q.p.toFixed(3),name:'chance of this from unrelated signals'}]}}).concat({v:D.compare.mismatched[k],title:`${REG[k]}, different recordings`})})),.6);
dumb('#att',order.map(k=>({name:REG[k],short:k,a:D.compare.attention[k].same,b:D.compare.attention[k].diff})).sort((p,q)=>(q.a-q.b)-(p.a-p.b)),{A:'Following the same voice',B:'Following different voices',xlab:'Agreement between two people (correlation)',alt:'Agreement between people by region when they follow the same or different voices'});

/* imagined */
const N=['alpha','bravo','charlie','delta','echo'],I=D.compare.imagined.top;
heat('#img',['First telling',...N.map(n=>n+' (2nd)')],N.map((n,i)=>({name:n,cells:N.map((m,j)=>({v:I.C[i][j]-I.off,bold:i===j,title:`${n}, first telling and ${m}, second telling`,rows:[{value:f2(I.C[i][j]-I.off),name:'above the average mismatched pair'}]}))})),.22);

/* edges */
lines('#edge',{x:Array.from({length:61},(_,i)=>i*2),series:[['AC','--s1'],['EBA','--s2'],['FFA','--s3']].map(([k,c])=>({name:REG[k],y:D.edge[k],color:c})),xlab:'Seconds into the cleaned recording',ylab:'Standard deviations from average',xname:v=>v+' s',H:250,alt:'Average signal at the start of the recordings'});
