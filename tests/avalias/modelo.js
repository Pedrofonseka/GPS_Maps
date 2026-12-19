/* Processo-modelo da AvaLias — teste de regressão antes de cada publicação.
   Corre com:  python3 tests/avalias/run.py   (ver README.md) */
window.__MODELO=async()=>{
 const LOG=[];const bad=(w,t)=>{const m=String(t).match(/.{0,50}(NaN|undefined|\[object Object\]|Infinity|null €|€ null).{0,50}/g);if(m)LOG.push(w+': '+[...new Set(m)].slice(0,4).join(' ¦ '))};
 const wait=t=>new Promise(r=>setTimeout(r,t));
 const p=newProc();alP(p);procs.push(p);S.pid=p.id;p.codigo='MODELO';
 const r=ensureRel(p);Object.assign(r,{entidade:'Tribunal Judicial de Viseu',procJud:'3419/20.7 T8VIS',objeto:'Moradia, loja, terrenos, veículo e móveis',contexto:'Inventário',parte1:'Helena Paula Lopes Cravo',parte2:'Graciano de Almeida Cabral'});
 ['Relação de situações a analisar','Caderneta(s) predial(ais)','Plantas','Alvará de utilização','Certidão(ões) de registo permanente'].forEach(d=>r.docs[d]=true);r.docNF={'Plantas':true,'Alvará de utilização':true};r.docObs={'Relação de situações a analisar':'Há dúvidas na quantidade de situações'};
 const nv=(tipo,nm)=>{const a=alNew(p);p.anomalias.push(a);const x=a.al;x.tipo=tipo;x.designacao=nm;x.car=x.car||{};return a};
 /* 1 EDC — moradia com a ficha completa */
 let a=nv('MOR','Moradia isolada');let x=a.al;a.descricao='Casa de habitação com três pavimentos';x.artigos=[{art:'U - 2044'}];x.localidade='Soutinho';x.morada='3550-254 Pindo';a.vis={gps:{lat:40.682289,lon:-7.757882},data:'2026-12-10',notas:'Fissuras na fachada norte; humidade na cave.',cv:['ie']};
 x.ar={abp:{src:'OUT',v:'264.28'},abd:{src:'OUT',v:'165.76'},at:{src:'OUT',v:'1800'}};x.discrC='Configurações ou construções';x.discr='anexo de 20 m² não declarado na caderneta';
 const c=cgX(a),G=cgGrid(),F={};G.topics.forEach(t=>t.fields.forEach(f=>F[f.id.split('.').pop()]=f));
 const set=(k,v,cm)=>{const f=F[k];if(!f)return;c.v[f.id]=f.k==='mul'?(Array.isArray(v)?v:[v]):v;if(cm)c.c[f.id]=cm};
 set('aglomerado_de_referencia','Aldeia');set('centralidade','Periferia');set('proximidades_equipamentos_e_servicos','Inexistentes');set('padrao_urbano','Descontextualizado');window.__T=1;set('urbanidade_periferica',['Agro/florestal']);set('consolidacao_edificativa','Nula');set('tendencia_de_desenvolvimento','Nula');set('tipo_de_acesso_ao_local','7 — Estrada');set('infraestruturas_existentes',['Rede de Água','Rede de Saneamento']);
 set('dimensao','Excessiva');set('configuracao','Regular');set('morfologia',['Plana','Suave']);set('existencia_de_rocha','Não detetada');set('relacao_frente_profundidade','Normal');set('altimetria','À cota do acesso');set('reserva_de_area','Generosa','Mas não edificável');set('orientacao_solar','Aceitável');
 set('nuf_nucleos_funcionais','1 - casa\n2 – anexos');set('morfologia_n_pisos_acima','3');set('morfologia_n_pisos_abaixo','0');set('composicao_por_piso','R/C: Garagem, Garrafeira, Salão\nPiso 1: Cozinha, átrio');
 set('estado_de_originalidade','Aparentemente original');set('tipo_de_cobertura',['Telhado cerâmico convencional, sobre Laje de betão']);set('estrutura',['Betão Armado']);set('paredes',['Alvenaria']);set('caixilharia',['Alumínio','Vidro Duplo'],'Estores');set('tetos',['Gesso pintado']);set('pavimentos',['Cerâmico','Flutuante']);
 set('estado_da_construcao','Concluído');set('idade_provavel_fundamento','Caderneta predial');set('idade_provavel','15-20 anos');set('estado_de_conservacao','Aceitável');set('anomalias_relevantes_que_prejudiquem_o_uso',['Zonas com fissuração','Zonas com humidade','Zonas com infiltração','Zonas com condensação']);
 set('espaciosidade','Muito boa');set('garagem_estacionamento','Bom');set('interligacao_de_zonas','Normal','Escadas interiores com degraus altos');set('interligacao_de_zonas_tipo','Pelo Interior');set('fontes_de_energia_alternativa','Painéis solares');set('estado_de_aptidao_para_uso_normal','Condicionada','A casa apresenta várias anomalias de infiltração');set('onus_constrangimentos_de_uso',['Não referidas nem identificadas']);set('pavimentos_elevados',['Estrutura em laje/placa de betão']);set('pavimento_do_solo',['Argamassa/betão']);set('infraestruturas_existentes',['Rede de Água','Rede de Saneamento','Rede de Iluminação','Rede Pluvial','Rede de energia']);c.v[F.composicao_por_piso.id+'@Rés-do-chão']='x';set('pe_direito','Normal');set('classe_energetica',['NFN - Não fornecida']);set('ligacao_a_rede_publica_de_agua','Ligado');set('indicios_de_isolamento_termico','Maus');set('conforto_visual','Mau','humidades infiltrações e pontes térmicas');set('estado_de_salubridade','Comprometida','Há indícios francos de água no solo');set('privacidade','Normal');set('utilidade_atual',['Moradia']);set('estado_de_aptidao_para_uso_normal','Aceitável','A casa apresenta várias anomalias de infiltração');set('utilidade_potencial',['Moradia']);
 
 x.met={'Comparativo de mercado':true,'Custo (reposição depreciado)':true};{const G0=cgGrid().topics.flatMap(t=>t.fields),cc=cgX(a);const fc=G0.find(f=>/composicao_por_piso$/.test(f.id));if(fc)cc.v[fc.id]='Rés-do-chão - Cozinha, 2 quartos, marquise, instalação sanitária e arrumo\n1.º Andar - Varanda, sala, cozinha e 2 quartos'}x.atv='Normal';x.atvAp=true;x.pes=[{t:'Licenciamento',d:'Admite-se que as construções existentes são legalizáveis.'},{t:'',d:'A área do anexo é a medida no local.'}];x.mAdot='Comparativo de mercado';x.mer={uso:'Moradia',vref:'1100'};x.valAuto='met';alValSync(a);
 /* 2 loja — não visitada (dúvida se integra o objeto) */
 a=nv('LOJ','Loja comercial');a.al.artigos=[{art:'U - 2045'}];a.al.morada='Rua Direita, 12 – 3550-254 Pindo';a.descricao='Loja no rés-do-chão do prédio contíguo';a.vis=a.vis||{};a.vis.cv=['ne'];a.vis.cvMne='de acordo com a informação recebida, esta verba não integra o objeto da perícia';
 /* 3 TOF, 4 TAC */
 a=nv('TRN','Vessada');x=a.al;x.car.at='530';x.ar={at:{src:'OUT',v:'530'}};x.car.aglomerado='Aldeia';x.car.acesso='3 — Caminho agroflorestal';x.car.apLoc='TOF';x.car.tofLzu='Perto do aglomerado ou de habitações';x.car.tofAce='Caminho transitável';x.uAt=['Terreno agrícola'];x.met={'Rendimento de culturas (ajustado)':true};x.mer={uso:'Agrícola',vref:'2,00',kres:'0,9',k2:'2',k3:'1',k4:'0.96'};x.mAdot='Rendimento de culturas (ajustado)';x.refFund=['cul','hab'];x.refHabT='Valores habituais na região para vessadas de regadio.';
 a=nv('TRN','Lote');x=a.al;x.car.at='1000';x.car.pdmClasse='Solo urbano';x.ar={at:{src:'OUT',v:'1000'}};x.uAt=['Terreno'];x.met={'Comparativo de mercado':true};x.mer={uso:'Obra',vref:'900',k1:'0,35',k2:'0,10',k3:'1',k4:'1',k5:'0,3'};x.mAdot='Comparativo de mercado';
 /* 5 veículo, 6 móveis (valor manual, comentário de discrepância) */
 a=nv('VEI','Carrinha');x=a.al;x.met={'Comparativo de mercado':true};x.ar={qtd:{src:'OUT',v:'1'}};x.mer={uso:'Carrinha',vref:'8.500',k1:'0.8'};x.mAdot='Comparativo de mercado';
 a=nv('MOB','Móveis e recheio');a.al.valor='1500';a.al.discr='o auto de penhora refere 12 cadeiras; no local existem 8';
 p.anomalias.forEach((a,i)=>{a.ov=i+1});alP(p).bad=true;alP(p).badPct='10';p.anomalias[4].al.bad='15';p.anomalias[4].al.vceM='pct';
 const V=visitas(p)[0];V.d='10/12/2026';V.h='10:00';r.mand=[{n:'Dr. Rui Matos',q:'Mandatário da parte 2'}];V.pres=[{n:'Graciano de Almeida Cabral',q:'Interveniente processual - parte 2',tel:'912 345 678',em:'gcabral@mail.pt'},{n:'João Figueiredo',q:'Acompanhante não relacionado e sem intervenção',tel:'934 000 111'},{n:'Dr. Rui Matos',q:'Mandatário da parte 2'}];
 await saveProc();
 /* ecrãs: todas as vistas e todos os módulos de cada verba */
 for(const v of ['home','proc','vis','dash','anom','rel','defs']){S.sub=null;S.view=v;try{render()}catch(e){LOG.push('render '+v+': '+e.message)}await wait(120);bad('vista '+v,document.body.innerText)}
 for(const a of p.anomalias)for(const m of ['tudo','ident','loc','desc','vis','car','fotos','aval']){settings.mod=m;S.view='anom';S.sub='ficha';S.aid=a.id;try{render()}catch(e){LOG.push(`ficha ${alCode(p,a)} ${m}: `+e.message)}await wait(40);bad(`ficha ${alCode(p,a)} ${m}`,document.body.innerText)}
 settings.mod='tudo';S.sub=null;
 /* Word do relatório e das notas */
 const X=d=>d.replace(/<w:tab\/>/g,'\t').replace(/<\/w:tc>/g,' | ').replace(/<\/w:p>/g,'\n').replace(/<[^>]+>/g,'').replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>');
 let rel='',err='',notas='';
 try{window.ensureMap=async()=>true;const o=await buildRelat(p);window.__bytes=o.bytes;const z=await JSZip.loadAsync(o.bytes);rel=X(await z.file('word/document.xml').async('string'))}catch(e){err='relatório: '+e.message+' '+(e.stack||'').slice(0,300)}
 try{const n=notasDocx(p);if(n){const z=await JSZip.loadAsync(n);notas=X(await z.file('word/document.xml').async('string'))}}catch(e){err+=' notas: '+e.message}
 bad('Word',rel);bad('Notas',notas);
 /* processo vazio também tem de gerar */
 try{const q=newProc();alP(q);procs.push(q);await buildRelat(q)}catch(e){err+=' vazio: '+e.message}
 return JSON.stringify({LOG,err,rel,notas})};
window.__DOCX=()=>{let s='';const u=new Uint8Array(window.__bytes);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};
