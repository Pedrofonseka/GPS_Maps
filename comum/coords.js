/* @comum:coords v1.0 — coordenadas X,Y (cartográficas) ⇄ GPS (WGS84), sem rede: PT-TM06/ETRS89 (oficial, BUPi, caderneta, PDM recentes), Hayford-Gauss Datum 73, Datum Lisboa (militares e sem falsa origem) e UTM 29N. Projeção Transversa de Mercator + mudança de datum (3 parâmetros, EPSG) — rigor de ~1 m em PT-TM06 e UTM; poucos metros nos datums antigos. */
const COORDS=(()=>{
 const R=Math.PI/180,
  GRS80={a:6378137,f:1/298.257222101},WGS84={a:6378137,f:1/298.257223563},INTL={a:6378388,f:1/297},
  LAT0=39+40/60+5.73/3600,LON0=-(8+7/60+59.19/3600),LAT0H=39+40/60,LON0H=-(8+7/60+54.862/3600);
 /* id · nome · elipsoide · origem · falsa origem · deslocamento para WGS84 (m) */
 const SIS=[
  {id:'tm06',n:'PT-TM06 / ETRS89',c:'EPSG 3763 — oficial; BUPi, caderneta, PDM recentes',e:GRS80,lat0:LAT0,lon0:LON0,k0:1,fe:0,fn:0,d:null},
  {id:'d73',n:'Hayford-Gauss Datum 73',c:'EPSG 27493 — cartografia dos anos 70-2000',e:INTL,lat0:LAT0H,lon0:LON0H,k0:1,fe:180.598,fn:-86.99,d:[-223.237,110.193,36.649]},
  {id:'lxm',n:'Datum Lisboa — militares',c:'EPSG 20790 — Carta Militar 1:25 000 (IGeoE)',e:INTL,lat0:LAT0H,lon0:LON0H,k0:1,fe:200000,fn:300000,d:[-304.046,-60.576,103.64]},
  {id:'lx',n:'Datum Lisboa',c:'EPSG 20791 — Hayford-Gauss sem falsa origem',e:INTL,lat0:LAT0H,lon0:LON0H,k0:1,fe:0,fn:0,d:[-304.046,-60.576,103.64]},
  {id:'utm29',n:'UTM 29N / WGS84',c:'EPSG 32629 — GPS de mão, alguns levantamentos',e:WGS84,lat0:0,lon0:-9,k0:0.9996,fe:500000,fn:0,d:null}];
 const get=id=>SIS.find(s=>s.id===id)||SIS[0];
 const E=e=>{const e2=e.f*(2-e.f);return {a:e.a,e2,ep2:e2/(1-e2)}};
 const arc=(a,e2,p)=>{const e4=e2*e2,e6=e4*e2;return a*((1-e2/4-3*e4/64-5*e6/256)*p-(3*e2/8+3*e4/32+45*e6/1024)*Math.sin(2*p)+(15*e4/256+45*e6/1024)*Math.sin(4*p)-(35*e6/3072)*Math.sin(6*p))};
 function fwd(s,lat,lon){const {a,e2,ep2}=E(s.e),p=lat*R,N=a/Math.sqrt(1-e2*Math.sin(p)**2),T=Math.tan(p)**2,C=ep2*Math.cos(p)**2,A=(lon-s.lon0)*R*Math.cos(p),M=arc(a,e2,p),M0=arc(a,e2,s.lat0*R);
  return {x:s.fe+s.k0*N*(A+(1-T+C)*A**3/6+(5-18*T+T*T+72*C-58*ep2)*A**5/120),
   y:s.fn+s.k0*(M-M0+N*Math.tan(p)*(A*A/2+(5-T+9*C+4*C*C)*A**4/24+(61-58*T+T*T+600*C-330*ep2)*A**6/720))}}
 function inv(s,x,y){const {a,e2,ep2}=E(s.e),M=arc(a,e2,s.lat0*R)+(y-s.fn)/s.k0,mu=M/(a*(1-e2/4-3*e2*e2/64-5*e2**3/256)),r=Math.sqrt(1-e2),e1=(1-r)/(1+r),
   p1=mu+(3*e1/2-27*e1**3/32)*Math.sin(2*mu)+(21*e1*e1/16-55*e1**4/32)*Math.sin(4*mu)+(151*e1**3/96)*Math.sin(6*mu)+(1097*e1**4/512)*Math.sin(8*mu),
   N1=a/Math.sqrt(1-e2*Math.sin(p1)**2),T1=Math.tan(p1)**2,C1=ep2*Math.cos(p1)**2,R1=a*(1-e2)/Math.pow(1-e2*Math.sin(p1)**2,1.5),D=(x-s.fe)/(N1*s.k0);
  return {lat:(p1-N1*Math.tan(p1)/R1*(D*D/2-(5+3*T1+10*C1-4*C1*C1-9*ep2)*D**4/24+(61+90*T1+298*C1+45*T1*T1-252*ep2-3*C1*C1)*D**6/720))/R,
   lon:s.lon0+(D-(1+2*T1+C1)*D**3/6+(5-2*C1+28*T1-3*C1*C1+8*ep2+24*T1*T1)*D**5/120)/Math.cos(p1)/R}}
 /* mudança de datum por coordenadas geocêntricas (h=0) */
 function shift(lat,lon,from,to,d,sg){const f=E(from),p=lat*R,l=lon*R,N=f.a/Math.sqrt(1-f.e2*Math.sin(p)**2);
  let X=N*Math.cos(p)*Math.cos(l)+sg*d[0],Y=N*Math.cos(p)*Math.sin(l)+sg*d[1],Z=N*(1-f.e2)*Math.sin(p)+sg*d[2];
  const t=E(to),q=Math.hypot(X,Y);let la=Math.atan2(Z,q*(1-t.e2));for(let i=0;i<6;i++){const n=t.a/Math.sqrt(1-t.e2*Math.sin(la)**2);la=Math.atan2(Z+t.e2*n*Math.sin(la),q)}
  return {lat:la/R,lon:Math.atan2(Y,X)/R}}
 function toGps(x,y,id){const s=get(id);let g=inv(s,+x,+y);if(s.d)g=shift(g.lat,g.lon,s.e,WGS84,s.d,1);return {lat:+g.lat.toFixed(6),lon:+g.lon.toFixed(6)}}
 function fromGps(lat,lon,id){const s=get(id);let g={lat:+lat,lon:+lon};if(s.d)g=shift(g.lat,g.lon,WGS84,s.e,s.d,-1);const r=fwd(s,g.lat,g.lon);return {x:+r.x.toFixed(2),y:+r.y.toFixed(2)}}
 /* Portugal continental (onde estes sistemas valem) */
 const PTC=[[-8.95,41.88],[-8.7,42.1],[-8.15,42.2],[-7.9,41.9],[-7.2,41.95],[-6.55,42.0],[-6.15,41.6],[-6.75,41.0],[-6.85,40.3],[-6.95,39.7],[-7.45,39.7],[-6.95,39.1],[-7.05,38.75],[-6.9,38.2],[-7.45,37.55],[-7.35,37.15],[-8.0,36.9],[-9.05,36.95],[-8.85,37.9],[-9.6,38.7],[-9.5,39.3],[-8.95,40.2],[-8.75,40.9]];
 const inPT=g=>{if(!g||isNaN(g.lat)||isNaN(g.lon))return false;let c=false;for(let i=0,j=PTC.length-1;i<PTC.length;j=i++){const [xi,yi]=PTC[i],[xj,yj]=PTC[j];if((yi>g.lat)!==(yj>g.lat)&&g.lon<(xj-xi)*(g.lat-yi)/(yj-yi)+xi)c=!c}return c};
 /* lê «X, Y» — aceita M/P ou X/Y com rótulo (em qualquer ordem), ponto ou vírgula decimal, «;» ou espaço entre os dois, sinal − */
 function parse(raw){let t=String(raw||'').replace(/[−–]/g,'-').trim();if(!t)return null;
  const lab=k=>{const m=t.match(new RegExp('\\b'+k+'\\s*[:=]?\\s*(-?\\d[\\d ]*(?:[.,]\\d+)?)','i'));return m?+m[1].replace(/ /g,'').replace(',','.'):null};
  let x=lab('M')??lab('X'),y=lab('P')??lab('Y');if(x!=null&&y!=null&&!isNaN(x)&&!isNaN(y))return {x,y,lab:1};
  let n=t.includes(';')?t.split(';'):(t.match(/-?\d+(?:[.,]\d+)?/g)||[]);
  if(n.length===1&&/^-?\d+,\d+$/.test(n[0].trim()))n=n[0].split(',');
  n=n.map(v=>+String(v).trim().replace(/\s/g,'').replace(',','.')).filter(v=>!isNaN(v));if(n.length<2)return null;return {x:n[0],y:n[1]}}
 /* sistema provável pelos valores (o utilizador escolhe sempre) */
 function guess(x,y){if(x>100000&&x<900000&&y>4000000&&y<4700000)return 'utm29';if(x>50000&&x<400000&&y>0&&y<600000&&!inPT(toGps(x,y,'tm06')))return 'lxm';return 'tm06'}
 /* texto → GPS: usa o sistema escolhido; se não dá Portugal continental, tenta Y,X trocados e o sistema provável; devolve {lat,lon,x,y,sis,nota} */
 function interpret(raw,id){const v=parse(raw);if(!v)return null;if(Math.abs(v.x)<=180&&Math.abs(v.y)<=180)return null;/* são graus: não é X,Y */
  const tent=[[v.x,v.y,id,''],[v.y,v.x,id,'X e Y estavam trocados — corrigido'],[v.x,v.y,guess(v.x,v.y),'pelos valores, o sistema parece ser outro'],[v.y,v.x,guess(v.y,v.x),'X e Y trocados e outro sistema']];
  for(const [x,y,s,nota] of tent){if(v.lab&&nota.startsWith('X e Y'))continue;const g=toGps(x,y,s);if(inPT(g))return {...g,x,y,sis:s,nota}}
  const g=toGps(v.x,v.y,id);return {...g,x:v.x,y:v.y,sis:id,nota:'fora de Portugal continental — confirme o sistema de coordenadas',fora:1}}
 const fmt=n=>(+n).toLocaleString('pt-PT',{minimumFractionDigits:2,maximumFractionDigits:2});
 const label=(x,y,id)=>`${get(id).n}: X (M) = ${fmt(x)} · Y (P) = ${fmt(y)}`;
 /* linha de entrada: sistema + caixa X,Y + botão; «tag» identifica o destino (o clique é tratado pela app) */
 function rowHTML(tag,sel){const s=get(sel).id;return `<div class="xyrow" style="display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:6px"><span class="muted" style="font-size:12px">ou X, Y:</span><select data-xysis="${tag}" style="flex:0 1 auto;width:auto" title="Sistema de coordenadas de origem">${SIS.map(o=>`<option value="${o.id}" ${o.id===s?'selected':''} title="${o.c}">${o.n}</option>`).join('')}</select><input data-xyin="${tag}" inputmode="text" placeholder="ex.: -25432.10, 164210.55" style="flex:1 1 170px;width:auto"><button type="button" class="secondary mini" data-xyconv="${tag}">→ GPS</button></div>`}
 return {SIS,get,toGps,fromGps,parse,guess,interpret,inPT,label,rowHTML}})();
/* @fim:coords */
