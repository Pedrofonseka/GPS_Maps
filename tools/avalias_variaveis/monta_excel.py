import json
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment,PatternFill,Border,Side
from openpyxl.utils import get_column_letter
R=json.load(open('/tmp/avalias_vars.json'))
import sys as _s,re as _r0
VER=(_r0.search(r'v(\d+\.\d+\.\d+)',_s.argv[1] if len(_s.argv)>1 else '') or [None,'?'])[1]
COLS=[('EDH','Moradia / edifício habitacional'),('FHB','Apartamento (fração habitacional)'),('FCS','Fração comércio / serviços'),('CAP','Construções de apoio'),('EIN','Edifício industrial'),('AMZ','Armazém'),('GAR','Garagem / estacionamento'),('TRR','Terreno (desdobra-se em TAC / TOF)'),('TAC','Terreno apto para construção'),('TOF','Terreno para outros fins'),('VEI','Veículo'),('MOB','Mobiliário / bens'),('SEP','Sepultura')]
VEIG={'Identificação do veículo','Documentação','Estado'}
def blk(r):
    g=r['grp']
    if r['col']=='VEI' and g in VEIG:return 'Veículos — '+g.lower()
    if g=='Caracterização':return 'Mobiliário / bens' if r['col']=='MOB' else 'Sepulturas'
    return {'Geral':'Geral — vistoria, áreas e utilidade atual','Contexto de Localização':'Contexto urbanístico','Contexto de localização urbana':'Contexto urbanístico','Contexto de localização':'Contexto urbanístico',
     'Caraterísticas do terreno':'Terreno — características','Terreno — características físicas (TOF)':'Terreno — características',
     'Consulta IGT – Instrumentos de gestão territorial (PDM: plantas de ordenamento e condicionantes, regulamento)':'Instrumentos de gestão territorial (PDM)',
     'Constituição':'Edificado — constituição','Caraterísticas físicas do edificado':'Edificado — características físicas','Estado físico':'Edificado — estado físico',
     'Estado funcional':'Funcionalidade','Elementos de Conforto':'Conforto','Utilidade':'Utilidade e situação potencial','Processo':'Processo','Vistoria':'Geral — vistoria, áreas e utilidade atual','Identificação da verba':'Identificação da verba','Áreas':'Geral — vistoria, áreas e utilidade atual','Aptidão edificativa (terrenos)':'Aptidão edificativa (terrenos)','Avaliação':'Avaliação'}.get(g,g)
ORD=['Processo','Identificação da verba','Geral — vistoria, áreas e utilidade atual','Contexto urbanístico','Terreno — características','Instrumentos de gestão territorial (PDM)','Edificado — constituição','Edificado — características físicas','Edificado — estado físico','Funcionalidade','Conforto','Aptidão edificativa (terrenos)','Utilidade e situação potencial','Avaliação','Veículos — identificação do veículo','Veículos — documentação','Veículos — estado','Mobiliário / bens','Sepulturas']
rows={};order=[]
# 3.12.101: variável com lista própria nos terrenos (ex.: Configuração, Uso atual) fica em duas linhas
_TT=('TAC','TOF','TRR');_op={}
for r in R:_op.setdefault(r['l'].strip().lower(),{}).setdefault(r['col'] in _TT,set()).add(r['opts'])
SPLIT={'uso atual','uso potencial'}
# 3.12.111: «Acessos ao local» dos TOF (caraterísticas físicas) é outra variável que a do contexto
SPLIT_TOF={'infraestruturas existentes'};BLK_TOF={}
# 3.12.116: «Acessos ao local» do contexto e o das caraterísticas físicas são variáveis diferentes (bloco entra na chave)
SPLIT_BLK={'acessos ao local'}
# 3.12.116: TRR só onde a variável é do terreno antes de se decidir TOF/TAC
TRR_ONLY={'|classificação do solo'}
for r in R:
    b=blk(r);k=(b if b.startswith(('Veículos','Mobiliário','Sepulturas')) else '')+'|'+r['l'].strip().lower()+('#ter' if r['col'] in _TT and r['l'].strip().lower() in SPLIT else '')+('#tof' if r['col']=='TOF' and r['l'].strip().lower() in SPLIT_TOF else '')+('#b:'+b if r['l'].strip().lower() in SPLIT_BLK else '')
    if k not in rows:rows[k]={'l':r['l'].strip(),'b':b,'opts':[],'c':set(),'k':set(),'obs':''};order.append(k)
    d=rows[k]
    if r['opts'] not in d['opts']:d['opts'].append(r['opts'])
    if r.get('obs') and not d['obs']:d['obs']=r['obs']
    d['c'].add(r['col']);d['k'].add({'Escolha':'Unívoca','Escolha (A/B/C)':'Cumulativa','Várias':'Cumulativa','Número':'Número','Texto':'Texto livre'}.get(r['tipo'],r['tipo']))
# 3.12.90: blocos e ordem das perguntas pela folha «Estruturar» do utilizador (ordem.json)
import os as _os
ORDEM=json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'ordem.json'),encoding='utf-8'))
_nk=lambda x:_r0.sub(r'\s+',' ',_r0.sub(r'\s*/\s*',' / ',x.strip().lower()))
OLD2NEW={'Processo':'Processo','Identificação da verba':'Identificação','Geral — vistoria, áreas e utilidade atual':'Geral — vistoria, áreas, quantidades','Contexto urbanístico':'Contexto urbanístico','Terreno — características':'Terreno — caraterísticas','Terreno — caraterísticas físicas':'Terreno — caraterísticas','Instrumentos de gestão territorial (PDM)':'Terreno — IGT (instrumentos de gestão territorial)','Edificado — constituição':'Edificado — composição','Edificado — características físicas':'Edificado — caraterísticas físicas','Edificado — estado físico':'Edificado — estado atual','Funcionalidade':'Edificado — funcionalidade','Conforto':'Edificado — conforto','Aptidão edificativa (terrenos)':'Aptidão edificativa (terrenos)','Utilidade e situação potencial':'Utilidade e potencial','Avaliação':'Avaliação'}
_esp=('Veículos','Mobiliário','Sepulturas')
for k,d in rows.items():
    pos=None
    _bt=k.split('#b:',1)[1] if '#b:' in k else (BLK_TOF.get(d['l'].strip().lower()) if k.endswith('#tof') else None)
    for bi,(bn,L) in enumerate(ORDEM):
        if _bt and bn.strip()!=_bt:continue

        if bn.startswith(_esp)!=d['b'].startswith(_esp):continue
        if d['b'].startswith(_esp) and bn.split(' —')[0]!=d['b'].split(' —')[0]:continue
        for li,l in enumerate(L):
            if _nk(l)==_nk(d['l']) and (not d['b'].startswith('Veículos') or bn==d['b']):pos=(bi,li);break
        if pos:break
    if pos:d['b']=ORDEM[pos[0]][0]
    else:
        nb0=OLD2NEW.get(d['b'],d['b']);bi=next((i for i,(bn,_) in enumerate(ORDEM) if bn==nb0),len(ORDEM));pos=(bi,999);d['b']=nb0
    d['pos']=pos
order.sort(key=lambda k:rows[k]['pos'])
for k0,d in rows.items():
    if k0 in TRR_ONLY:d['c']=(d['c']-{'TAC','TOF'})|{'TRR'}
ORD=[bn for bn,_ in ORDEM]+sorted({d['b'] for d in rows.values()}-{bn for bn,_ in ORDEM})
wb=Workbook();ws=wb.active;ws.title='Variáveis'
F=Font(name='Arial',size=10);FB=Font(name='Arial',size=10,bold=True);FH=Font(name='Arial',size=10,bold=True,color='FFFFFF');FBL=Font(name='Arial',size=11,bold=True,color='4A3420')
thin=Side(style='thin',color='BFB6A8');BD=Border(left=thin,right=thin,top=thin,bottom=thin)
hdr=['Variável','Hipóteses atuais (separadas por vírgulas)','Resposta\n(unívoca / cumulativa)','Bloco']+[f'{c}\n{n}' for c,n in COLS]+['Observações'];NC=len(hdr);hdr+=['Ordem atual','Nova ordem\n(preencher)']
for j,h in enumerate(hdr,1):
    c=ws.cell(1,j,h);c.font=FH;c.fill=PatternFill('solid',fgColor='6D4C2F');c.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center' if j>4 else 'left');c.border=BD
ws.row_dimensions[1].height=58
i=2;nb=0
for b in ORD:
    ks=[k for k in order if rows[k]['b']==b]
    if not ks:continue
    nb+=1;ws.merge_cells(start_row=i,start_column=1,end_row=i,end_column=NC+2)
    c=ws.cell(i,1,f'{nb}. {b}  ({len(ks)} variáve{"l" if len(ks)==1 else "is"})');c.font=FBL;c.fill=PatternFill('solid',fgColor='E6D3B8');c.alignment=Alignment(vertical='center');ws.row_dimensions[i].height=20;i+=1
    for sq,k in enumerate(ks,1):
        d=rows[k]
        for j,v in enumerate([d['l'],' | '.join(d['opts']),' / '.join(sorted(d['k'])),b],1):
            c=ws.cell(i,j,v);c.font=FB if j==1 else F;c.alignment=Alignment(wrap_text=True,vertical='top');c.border=BD
        for j,(cc,_) in enumerate(COLS,5):
            c=ws.cell(i,j,'X' if cc in d['c'] else None);c.font=FB;c.alignment=Alignment(horizontal='center',vertical='top');c.border=BD
            if cc in d['c']:c.fill=PatternFill('solid',fgColor='F3EBDD')
        c=ws.cell(i,NC,d['obs'] or None);c.border=BD;c.alignment=Alignment(wrap_text=True,vertical='top');c.font=F
        c=ws.cell(i,NC+1,f'{nb}.{sq:02d}');c.border=BD;c.font=F;c.alignment=Alignment(horizontal='center',vertical='top')
        c=ws.cell(i,NC+2);c.border=BD;c.font=FB;c.alignment=Alignment(horizontal='center',vertical='top');c.fill=PatternFill('solid',fgColor='FFF5C2')
        i+=1
ws.column_dimensions['A'].width=32;ws.column_dimensions['B'].width=70;ws.column_dimensions['C'].width=14;ws.column_dimensions['D'].width=22
for j in range(5,5+len(COLS)):ws.column_dimensions[get_column_letter(j)].width=11
ws.column_dimensions[get_column_letter(NC)].width=40;ws.column_dimensions[get_column_letter(NC+1)].width=10;ws.column_dimensions[get_column_letter(NC+2)].width=13
ws.freeze_panes='E2'
from openpyxl.worksheet.datavalidation import DataValidation
dv=DataValidation(type='list',formula1='"Unívoca,Cumulativa,Texto livre,Número"',allow_blank=True);ws.add_data_validation(dv);dv.add(f'C2:C{i}')

# ===== folha «Por tema»: variáveis do mesmo assunto em linhas seguidas, com o bloco onde estão hoje =====
import re as _re
TEMAS=[
 ('Processo e identificação',r'^(finalidade$|base de valor|tipo de direito|tipo de ativo|presenças|condições de vistoria)'),
 ('Áreas e documentos',r'fonte da área|desconformidades'),
 ('Localização e envolvente',r'aglomerado|centralidade|envolvente|proximidades|tendência'),
 ('Acessos, redes e infraestruturas',r'acesso|infraestruturas|^rede de|proximidade a vias'),
 ('Dimensão, forma e espaço',r'^dimensão|configuração|relação frente|reserva de área|espaciosidade|área exígua|pé-direito|composição por piso|n pisos|núcleos funcionais'),
 ('Relevo, solo e recursos naturais',r'morfologia$|altimetria|rocha|pedregosidade|profundidade do solo|natureza do solo|trabalhabilidade|recursos h|recursos e'),
 ('Exposição, luz, conforto e ambiente',r'exposição solar|iluminação|conforto|isolamento|práticas ambientais|salubridade|suscetibilidades|privacidade|vizinhança'),
 ('Restrições, ónus e planeamento',r'restrições|igt|publicação|classe de solo|categoria|designação no pdm|ran$|ren$|perigosidade|servidões|edificabilidade'),
 ('Construção — sistemas e materiais',r'cobertura|estrutura|paredes|caixilharia|tetos|pavimento'),
 ('Estado, qualidade e idade',r'estado da construção|qualidade edificativa|conservação|anomalias|idade provável|originalidade|^estado geral|estado operacional|^estado$|funcionamento'),
 ('Funcionalidade e espaços de apoio',r'^local p|aparcamento|instal\. sanitárias|cozinha|circulação|interligação|mobilidade|elevador'),
 ('Instalações, energia e segurança',r'energética|energias|gás|aqs|climatização|segurança'),
 ('Uso, utilidade e aptidão',r'utilidade|regime de uso|aptidão|estado produtivo|finalidade da parte|regime de exploração|densidade de povoamento|práticas de condução|critério de abordagem'),
 ('Avaliação e mercado',r'métodos|atratividade'),
]
def tema(d):
    if d['b'].startswith('Veículos'):return 'Veículos (ficha própria)'
    if d['b']=='Mobiliário / bens':return 'Mobiliário / bens (ficha própria)'
    if d['b']=='Sepulturas':return 'Sepulturas (ficha própria)'
    l=d['l'].lower()
    for t,rx in TEMAS:
        if _re.search(rx,l):return t
    return 'Outros'
def escala(d):
    o=' | '.join(d['opts']);ks=d['k']
    if 'Número' in ks:return 'Número'
    if 'Texto livre' in ks:return 'Texto livre'
    if _re.search(r'(^|, )\d+ ?[-—] ?(Muito|Bom|Elevad)',o):return 'Escala numerada'
    if _re.search(r'\bLigado\b',o):return 'Ligado / Desligado'
    if _re.search(r'(^|, )Sim(, |$)',o)and _re.search(r'(^|, )Não(, |$)',o):return 'Sim / Não'
    if _re.search(r'(^|, )(Aparentemente )?(Muito bo[mans]?s?|Bo[mans]s?|Muito Bom|Adequad[oa])(,|$)',o,_re.I):return 'Qualidade (Muito bom … Mau)'
    if _re.search(r'Excessiv|Elevad|Generosa',o):return 'Grau (Excessivo … Reduzido)'
    if _re.search(r'\b(NRD|NRI|NDT|NID)\b',o):return 'Deteção (NRD … tipos)'
    return 'Lista de tipos'
ECOR={'Qualidade (Muito bom … Mau)':'E3F0DA','Grau (Excessivo … Reduzido)':'FCE9C8','Deteção (NRD … tipos)':'F6DCDC','Lista de tipos':'E4ECF5','Sim / Não':'EDE3F3','Ligado / Desligado':'EDE3F3','Escala numerada':'FFF5C2','Número':'EEEEEE','Texto livre':'EEEEEE'}
EORD=list(ECOR)
TORD=[t for t,_ in TEMAS]+['Outros','Veículos (ficha própria)','Mobiliário / bens (ficha própria)','Sepulturas (ficha própria)']
T=wb.create_sheet('Por tema',1)
h2=['Tema','Escala de resposta','Variável','Bloco atual','Hipóteses atuais (separadas por vírgulas)','Resposta\n(unívoca / cumulativa)']+[f'{c}\n{n}' for c,n in COLS]+['Observações'];N2=len(h2)
for j,h in enumerate(h2,1):
    c=T.cell(1,j,h);c.font=FH;c.fill=PatternFill('solid',fgColor='6D4C2F');c.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center' if j>6 else 'left');c.border=BD
T.row_dimensions[1].height=58
G={}
for k in order:
    d=rows[k];G.setdefault(tema(d),[]).append(d)
r2=2;nt=0
for t in TORD:
    L2=G.get(t)
    if not L2:continue
    nt+=1;L2.sort(key=lambda d:(EORD.index(escala(d)),d['l'].lower()))
    T.merge_cells(start_row=r2,start_column=1,end_row=r2,end_column=N2)
    c=T.cell(r2,1,f'{nt}. {t}  ({len(L2)} variáve{"l" if len(L2)==1 else "is"})');c.font=FBL;c.fill=PatternFill('solid',fgColor='E6D3B8');c.alignment=Alignment(vertical='center');T.row_dimensions[r2].height=20;r2+=1
    for d in L2:
        e=escala(d)
        for j,v in enumerate([t,e,d['l'],d['b'],' | '.join(d['opts']),' / '.join(sorted(d['k']))],1):
            c=T.cell(r2,j,v);c.font=FB if j==3 else F;c.alignment=Alignment(wrap_text=True,vertical='top');c.border=BD
        T.cell(r2,2).fill=PatternFill('solid',fgColor=ECOR[e])
        for j,(cc,_) in enumerate(COLS,7):
            c=T.cell(r2,j,'X' if cc in d['c'] else None);c.font=FB;c.alignment=Alignment(horizontal='center',vertical='top');c.border=BD
            if cc in d['c']:c.fill=PatternFill('solid',fgColor='F3EBDD')
        c=T.cell(r2,N2,d['obs'] or None);c.border=BD;c.alignment=Alignment(wrap_text=True,vertical='top');c.font=F
        r2+=1
for col,w in zip('ABCDEF',[24,22,30,24,64,14]):T.column_dimensions[col].width=w
for j in range(7,7+len(COLS)):T.column_dimensions[get_column_letter(j)].width=11
T.column_dimensions[get_column_letter(N2)].width=40
T.freeze_panes='G2';T.auto_filter.ref=f'A1:{get_column_letter(N2)}{r2-1}'
dv2=DataValidation(type='list',formula1='"Unívoca,Cumulativa,Texto livre,Número"',allow_blank=True);T.add_data_validation(dv2);dv2.add(f'F2:F{r2-1}')
L=wb.create_sheet('Leia-me')
txt=[('AvaLias — variáveis de caracterização por tipo de ativo',FB),('Estado da app: versão '+VER+' — todas as variáveis com lista de hipóteses que a app usa. Extraído automaticamente das listas da app.',F),('',F),
('Como validar',FB),('• As variáveis estão agrupadas por blocos (linhas castanhas), pela ordem da ficha.',F),
('• Coluna A: a variável. Coluna B: as hipóteses que a app oferece hoje («[comentário]» = pode escrever-se um comentário; as hipóteses que têm vírgulas no próprio texto vêm entre «»; «|» separa as listas que a mesma variável tem em fichas diferentes).',F),
('• Coluna C: tipo de resposta — «Unívoca» (escolhe-se uma só hipótese), «Cumulativa» (podem marcar-se várias), «Texto livre» ou «Número». Escolhe-se na lista da célula.',F),('• Coluna D: o bloco. Colunas E a P: um tipo de ativo cada. O «X» já preenchido é o que a app faz HOJE.',F),
('• Para validar: apague o X onde a variável não se aplica; escreva X onde falta; corrija as hipóteses na coluna B; acrescente linhas para variáveis novas no bloco certo; use «Observações» para regras ou dúvidas.',F),
('• Exemplo: na linha «Elevador ou similar», manter X em «Apartamento» e escrever X noutro tipo onde também se aplique.',F),('',F),('Ordem das perguntas (folha «Variáveis»)',FB),('• «Ordem atual» (ex.: 4.03 = bloco 4, 3.ª pergunta) é a sequência que a app segue hoje no ecrã e no Word.',F),('• Em «Nova ordem» escreva a sequência pretendida com o mesmo formato (bloco.posição, ex.: 4.01). Pode também mudar uma variável de bloco (ex.: 9.05) ou mudar a ordem dos blocos. Deixe em branco o que fica como está.',F),('',F),('Folha «Por tema»',FB),('• As mesmas variáveis, agrupadas por assunto (ex.: todas as de luz e conforto, todas as de estado) em linhas seguidas; a coluna «Bloco atual» diz em que bloco do ecrã estão hoje.',F),('• Dentro de cada tema, ordenadas pela escala de resposta (cor na coluna B): Qualidade (Muito bom … Mau), Grau (Excessivo … Reduzido), Deteção (NRD …), Lista de tipos, Sim / Não, etc. — assim vê-se logo onde escalas parecidas não batem certo.',F),('• Pode corrigir em qualquer das duas folhas (diga-me em qual); mudar o «Bloco atual» ou o tema de uma variável também é válido. Tem filtros no cabeçalho.',F),('',F),
('Notas',FB),('• Edifícios, frações e construções (EDH a GAR) usam a grelha de caracterização; terrenos, veículos, mobiliário e sepulturas usam a ficha própria.',F),
('• Máquinas/equipamentos ainda não têm ficha própria.',F)]
for k,(t,f) in enumerate(txt,1):
    c=L.cell(k,1,t);c.font=f;c.alignment=Alignment(wrap_text=True)
L.column_dimensions['A'].width=120
import sys;wb.save(sys.argv[1] if len(sys.argv)>1 else 'AvaLias_variaveis.xlsx');print(len(order),nb)
