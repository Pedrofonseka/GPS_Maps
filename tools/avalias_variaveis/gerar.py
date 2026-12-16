"""Gera o Excel «variáveis por tipo de ativo» a partir da própria app (avalias/index.html).
Uso: python3 tools/avalias_variaveis/gerar.py SAIDA.xlsx   (precisa de playwright + chromium)
Regra do Pedro: sempre que se mexe na estruturação (listas, nomes, tipos de ativo), envia-se esta folha atualizada."""
import subprocess,time,json,re,sys,os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__));APP=os.path.join(D,'..','..','avalias')
srv=subprocess.Popen(['python3','-m','http.server','8799','--directory',APP],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('http://localhost:8799/index.html');pg.wait_for_timeout(2500)
    pg.add_script_tag(path=os.path.join(D,'extrai_fichas.js'));pg.add_script_tag(path=os.path.join(D,'extrai_gerais.js'))
    R=json.loads(pg.evaluate('window.__RUNXL()'))+json.loads(pg.evaluate('window.__RUNXL2()'));ver=pg.evaluate('VERSION');b.close()
finally: srv.kill()
for r in R:
  r['l']=re.sub(r'\b([pc]) / ',r'\1/ ',re.sub(r'\s*/\s*',' / ',r['l'].strip()))
  if re.match(r'(?i)^(regime de uso|aptidão para o uso)',r['l']):r['grp']='Utilidade'
  if r['grp']=='Terreno — características físicas':r['grp']='Terreno — características físicas (TOF)'
json.dump(R,open('/tmp/avalias_vars.json','w'))
src=open(os.path.join(D,'monta_excel.py')).read()
src=re.sub(r"versão 3\.\d+\.\d+ \([^)]*\)",f"versão {ver}",src)
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else f'AvaLias_variaveis_por_tipo_de_ativo_v{ver}.xlsx'];exec(compile(src,'monta_excel.py','exec'))
print('gerado',sys.argv[1])
