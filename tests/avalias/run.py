#!/usr/bin/env python3
"""Teste de regressão da AvaLias com o processo-modelo.
   python3 tests/avalias/run.py            → corre e compara com a referência
   python3 tests/avalias/run.py --aceitar  → grava o resultado atual como nova referência"""
import subprocess,time,json,base64,sys,os,difflib,re,shutil
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));APP=os.path.join(H,'..','..','avalias');OUT=os.path.join(H,'out');os.makedirs(OUT,exist_ok=True)
srv=subprocess.Popen([sys.executable,'-m','http.server','8766','--directory',APP],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900});errs=[]
  pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append('console: '+m.text[:200]))
  pg.goto('http://localhost:8766/index.html');pg.wait_for_timeout(2500);pg.add_script_tag(path=os.path.join(H,'modelo.js'))
  r=json.loads(pg.evaluate('window.__MODELO()'))
  try: open(os.path.join(OUT,'relatorio.docx'),'wb').write(base64.b64decode(pg.evaluate('window.__DOCX()')))
  except Exception as e: errs.append('docx: '+str(e))
  ver=pg.evaluate('VERSION');b.close()
finally: srv.kill()
norm=lambda t:re.sub(r'(janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro) de \d{4}','<mês> de <ano>',t,flags=re.I)
cur={'relatorio':norm(r['rel']),'notas':norm(re.sub(r'\d{2}/\d{2}/\d{4}$','<data>',r['notas'],flags=re.M))}
for k,v in cur.items():open(os.path.join(OUT,k+'.txt'),'w').write(v)
falhas=r['LOG']+([r['err']] if r['err'] else [])+errs
print(f'AvaLias {ver} — processo-modelo')
print('Erros / valores estranhos:', 'nenhum' if not falhas else '')
for f in falhas[:30]:print('  ✗',f)
if '--aceitar' in sys.argv:
 for k in cur:shutil.copy(os.path.join(OUT,k+'.txt'),os.path.join(H,'ref_'+k+'.txt'))
 print('Referência atualizada.');sys.exit(1 if falhas else 0)
for k,v in cur.items():
 rf=os.path.join(H,'ref_'+k+'.txt')
 if not os.path.exists(rf):print(f'{k}: sem referência (corra com --aceitar)');continue
 d=list(difflib.unified_diff(open(rf).read().splitlines(),v.splitlines(),'referência','atual',n=1,lineterm=''))
 print(f'{k}: {"igual à referência" if not d else str(sum(1 for l in d if l[:1] in "+-" and l[:3] not in ("+++","---")))+" linha(s) diferentes"}')
 for l in d[:80]:print('   ',l[:200])
sys.exit(1 if falhas else 0)
