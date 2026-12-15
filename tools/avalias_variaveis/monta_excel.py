import json
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment,PatternFill,Border,Side
from openpyxl.utils import get_column_letter
R=json.load(open('/tmp/avalias_vars.json'))
COLS=[('EDH','Moradia / edifício habitacional'),('FHB','Apartamento (fração habitacional)'),('FCS','Fração comércio / serviços'),('CAP','Construções de apoio'),('EIN','Edifício industrial'),('AMZ','Armazém'),('GAR','Garagem / estacionamento'),('TOF','Terreno agroflorestal (TOF)'),('TAC','Terreno para construção (TAC)'),('VEI','Veículo'),('MOB','Mobiliário / bens'),('SEP','Sepultura')]
VEIG={'Identificação do veículo','Documentação','Estado'}
def blk(r):
    g=r['grp']
    if r['col']=='VEI' and g in VEIG:return 'Veículos — '+g.lower()
    if g=='Caracterização':return 'Mobiliário / bens' if r['col']=='MOB' else 'Sepulturas'
    return {'Geral':'Geral — vistoria, áreas e utilidade atual','Contexto de Localização':'Contexto de localização','Contexto de localização urbana':'Contexto de localização',
     'Caraterísticas do terreno':'Terreno — características','Terreno — características físicas (TOF)':'Terreno — características',
     'Consulta IGT – Instrumentos de gestão territorial (PDM: plantas de ordenamento e condicionantes, regulamento)':'Instrumentos de gestão territorial (PDM)',
     'Constituição':'Edificado — constituição','Caraterísticas físicas do edificado':'Edificado — características físicas','Estado físico':'Edificado — estado físico',
     'Estado funcional':'Funcionalidade','Elementos de Conforto':'Conforto','Utilidade':'Utilidade e situação potencial','Processo':'Processo','Vistoria':'Geral — vistoria, áreas e utilidade atual','Identificação da verba':'Identificação da verba','Áreas':'Geral — vistoria, áreas e utilidade atual','Aptidão edificativa (terrenos)':'Aptidão edificativa (terrenos)','Avaliação':'Avaliação'}.get(g,g)
ORD=['Processo','Identificação da verba','Geral — vistoria, áreas e utilidade atual','Contexto de localização','Terreno — características','Instrumentos de gestão territorial (PDM)','Edificado — constituição','Edificado — características físicas','Edificado — estado físico','Funcionalidade','Conforto','Aptidão edificativa (terrenos)','Utilidade e situação potencial','Avaliação','Veículos — identificação do veículo','Veículos — documentação','Veículos — estado','Mobiliário / bens','Sepulturas']
rows={};order=[]
for r in R:
    b=blk(r);k=(b if b.startswith(('Veículos','Mobiliário','Sepulturas')) else '')+'|'+r['l'].strip().lower()
    if k not in rows:rows[k]={'l':r['l'].strip(),'b':b,'opts':[],'c':set(),'k':set()};order.append(k)
    d=rows[k]
    if r['opts'] not in d['opts']:d['opts'].append(r['opts'])
    d['c'].add(r['col']);d['k'].add({'Escolha':'Unívoca','Escolha (A/B/C)':'Cumulativa','Várias':'Cumulativa','Número':'Número','Texto':'Texto livre'}.get(r['tipo'],r['tipo']))
wb=Workbook();ws=wb.active;ws.title='Variáveis'
F=Font(name='Arial',size=10);FB=Font(name='Arial',size=10,bold=True);FH=Font(name='Arial',size=10,bold=True,color='FFFFFF');FBL=Font(name='Arial',size=11,bold=True,color='4A3420')
thin=Side(style='thin',color='BFB6A8');BD=Border(left=thin,right=thin,top=thin,bottom=thin)
hdr=['Variável','Hipóteses atuais (separadas por vírgulas)','Resposta\n(unívoca / cumulativa)','Bloco']+[f'{c}\n{n}' for c,n in COLS]+['Observações'];NC=len(hdr)
for j,h in enumerate(hdr,1):
    c=ws.cell(1,j,h);c.font=FH;c.fill=PatternFill('solid',fgColor='6D4C2F');c.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center' if j>4 else 'left');c.border=BD
ws.row_dimensions[1].height=58
i=2;nb=0
for b in ORD:
    ks=[k for k in order if rows[k]['b']==b]
    if not ks:continue
    nb+=1;ws.merge_cells(start_row=i,start_column=1,end_row=i,end_column=NC)
    c=ws.cell(i,1,f'{nb}. {b}  ({len(ks)} variáveis)');c.font=FBL;c.fill=PatternFill('solid',fgColor='E6D3B8');c.alignment=Alignment(vertical='center');ws.row_dimensions[i].height=20;i+=1
    for k in ks:
        d=rows[k]
        for j,v in enumerate([d['l'],' | '.join(d['opts']),' / '.join(sorted(d['k'])),b],1):
            c=ws.cell(i,j,v);c.font=FB if j==1 else F;c.alignment=Alignment(wrap_text=True,vertical='top');c.border=BD
        for j,(cc,_) in enumerate(COLS,5):
            c=ws.cell(i,j,'X' if cc in d['c'] else None);c.font=FB;c.alignment=Alignment(horizontal='center',vertical='top');c.border=BD
            if cc in d['c']:c.fill=PatternFill('solid',fgColor='F3EBDD')
        c=ws.cell(i,NC);c.border=BD;c.alignment=Alignment(wrap_text=True,vertical='top');c.font=F
        i+=1
ws.column_dimensions['A'].width=32;ws.column_dimensions['B'].width=70;ws.column_dimensions['C'].width=14;ws.column_dimensions['D'].width=22
for j in range(5,5+len(COLS)):ws.column_dimensions[get_column_letter(j)].width=11
ws.column_dimensions[get_column_letter(NC)].width=40
ws.freeze_panes='E2'
from openpyxl.worksheet.datavalidation import DataValidation
dv=DataValidation(type='list',formula1='"Unívoca,Cumulativa,Texto livre,Número"',allow_blank=True);ws.add_data_validation(dv);dv.add(f'C2:C{i}')
L=wb.create_sheet('Leia-me')
txt=[('AvaLias — variáveis de caracterização por tipo de ativo',FB),('Estado da app: versão 3.12.75 (15/12/2026) — todas as variáveis com lista de hipóteses que a app usa. Extraído automaticamente das listas da app.',F),('',F),
('Como validar',FB),('• As variáveis estão agrupadas por blocos (linhas castanhas), pela ordem da ficha.',F),
('• Coluna A: a variável. Coluna B: as hipóteses que a app oferece hoje («[comentário]» = pode escrever-se um comentário; as hipóteses que têm vírgulas no próprio texto vêm entre «»; «|» separa as listas que a mesma variável tem em fichas diferentes).',F),
('• Coluna C: tipo de resposta — «Unívoca» (escolhe-se uma só hipótese), «Cumulativa» (podem marcar-se várias), «Texto livre» ou «Número». Escolhe-se na lista da célula.',F),('• Coluna D: o bloco. Colunas E a P: um tipo de ativo cada. O «X» já preenchido é o que a app faz HOJE.',F),
('• Para validar: apague o X onde a variável não se aplica; escreva X onde falta; corrija as hipóteses na coluna B; acrescente linhas para variáveis novas no bloco certo; use «Observações» para regras ou dúvidas.',F),
('• Exemplo: na linha «Existência de Elevador», manter X em «Apartamento» e escrever X noutro tipo onde também se aplique.',F),('',F),
('Notas',FB),('• Edifícios, frações e construções (EDH a GAR) usam a grelha de caracterização; terrenos, veículos, mobiliário e sepulturas usam a ficha própria.',F),
('• Máquinas/equipamentos ainda não têm ficha própria.',F)]
for k,(t,f) in enumerate(txt,1):
    c=L.cell(k,1,t);c.font=f;c.alignment=Alignment(wrap_text=True)
L.column_dimensions['A'].width=120
import sys;wb.save(sys.argv[1] if len(sys.argv)>1 else 'AvaLias_variaveis.xlsx');print(len(order),nb)
