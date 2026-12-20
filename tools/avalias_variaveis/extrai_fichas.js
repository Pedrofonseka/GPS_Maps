window.__RUNXL=()=>{const R=[];const push=(grp,l,opts,col,tipo,obs)=>R.push({grp,l,opts,col,tipo,obs});
 const NAN=x=>x;const fmtO=(f)=>f.k==='txt'||f.k==='t'||!(f.o||[]).length?(f.k==='num'?'(número)':'(texto livre)'):f.o.map(x=>x.includes(',')?'«'+x+'»':x).join(', ')+(f.com?', [comentário]':'');
 // gerais
 const GER=['EDH','FHB','FCS','CAP','EIN','AMZ','GAR','TOF','TAC','VEI','MOB','SEP'];
 for(const c of GER){push('Geral','Condições de vistoria',CV_OPT.map(x=>x[1]).join(', ')+', [motivo em B e C]',c,'Escolha (A/B/C)');}
 for(const c of GER.filter(c=>!['VEI','MOB','SEP'].includes(c))){push('Geral','Áreas e Quantidades — Situações discrepantes',DISCR_OPT.join(', ')+', [comentário]',c,'Escolha');}
 // grelha (edifícios / frações / construções)
 for(const fc of ['EDH','FHB','FCS','CAP','EIN','AMZ','GAR']){for(const t of cgTopics(fc))for(const f of t.fields){if(/potencial/i.test(f.l)&&/utilidade/i.test(t.t)){}push(t.t,f.l,fmtO(f),fc,f.k==='mul'?'Várias':f.k==='uni'?'Escolha':f.k==='num'?'Número':'Texto')}}
 // ficha antiga: terrenos, veículos, mobiliário, sepulturas
 const FM={ter:['TOF','TAC'],vei:['VEI'],mob:['MOB'],sep:['SEP']};
 for(const [fam,cols] of Object.entries(FM)){let g='';for(const f of AL_CAR[fam]){if(f[0]==='g'){g=f[1];continue}if(['_uat','infraModo','idModo','infraQ'].includes(f[0]))continue;if(fam==='ter'&&TER_OFF.includes(f[0]))continue;if(fam==='vei'&&['regUso','aptUso'].includes(f[0]))g='Utilidade';const [k,l,tp,lst]=f;const L=lst&&AL_LISTS[lst];const o=tp==='c'||tp==='m'?(L||[]).map(x=>x.includes(',')?'«'+x+'»':x).join(', ')+(['ter','vei'].includes(fam)&&TER_COM.includes(k)?', [comentário]':''):tp==='n'?'(número)':'(texto livre)';
   for(const c of cols){if(c==='TAC'&&TER_TOFONLY.includes(k))continue;if(c==='TOF'&&TER_TACONLY.includes(k))continue;if(fam==='ter'&&IGT_ONLY[k]&&IGT_ONLY[k]!==c)continue;push(g||'Caracterização',l,o,c,tp==='c'?'Escolha':tp==='m'?'Várias':tp==='n'?'Número':'Texto',fam==='ter'&&pdmCar().includes(f)?'Terrenos: só se houver dúvida TOF/TAC (ou se for TAC). O resultado dos IGT prevalece.':fam==='ter'&&(TER_TOFONLY.includes(k)||TER_TACONLY.includes(k))?'Terrenos: aparece depois de decidido TOF/TAC (no local ou pelos IGT).':'')}}}
 return JSON.stringify(R)};
