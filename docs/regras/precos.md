# Base de preços partilhada — v1.7 (2026-12-31)

**Princípio:** um valor de referência é um **indicador** (não um método). Ajustado por coeficientes, traduz o valor de mercado. A base de preços é uma só para todas as apps.

**Os valores são sempre líquidos, sem IVA.**

## Modelo de dados
Cada linha: **grupo · descrição · unidade · valor · data · fonte** (data e fonte obrigatórias) e, desde a v1.4, o **código** (campo `k`): **CUD** custo direto (soma indiretos e margem) ou **PRF** preço de referência (já inclui indiretos e margem); vazio = por classificar. No Excel é a última coluna, «Código». As apps com motor anterior ignoram o campo.

| Grupo | Significado |
|---|---|
| AGR | Agrícolas |
| ARV | Árvores |
| BFT | Benfeitorias |
| DIV | Diversos |
| FLO | Florestais |
| IMO | Imobiliário |
| MEQ | Máquinas e equipamentos |
| OBR | Obras |

- **Unidade esperada por grupo** (vem preenchida; aceita-se ou corrige-se; ao mudar o grupo, muda se ainda era a do grupo anterior): AGR €/m² · ARV €/un · BFT €/un · DIV €/un · FLO €/m² · IMO €/m² · MEQ €/un · OBR €/m².
- Ordenação: grupo e descrição por ordem alfabética; na mesma descrição, do mais recente para o mais antigo.
- Filtro por grupo (abre já no grupo da app/ativo) e pesquisa por descrição ou fonte.
- **Valores muito idênticos** (mesmo grupo, descrição e unidade; diferença ≤ 2 %): assinalados com ⚠ e aviso — **não se eliminam automaticamente**.
- Eliminar uma linha deixa um registo (para não voltar ao ler o ficheiro de outro aparelho).

## Onde fica e como passa
- No aparelho: `localStorage['gpsmaps_base_precos']` — comum às apps abertas no mesmo endereço e no mesmo navegador.
- Entre aparelhos e entre apps instaladas no ecrã do iPhone: ficheiro **«Base_de_precos.json»** no iCloud Drive (`kind: BASE_PRECOS`, `rows`, `del`).
  - **⬇ Ler a base de preços** — escolher o ficheiro; junta o que é novo, sem duplicar, e aplica as eliminações.
  - **⬆ Guardar a base de preços** — grava o ficheiro (no iPhone abre «Guardar em Ficheiros» → iCloud Drive).

## Uso nas apps
- **Método de mercado** (AvaLias, qualquer ativo): Vun = VRef × K1 × … × Kn (coeficientes multiplicativos, 2 casas); valor = Vun × quantidade (AEq, área do terreno ou QTD). Os K dependem do grupo de ativo (TOF, TAC, EDC, VEI, MEQ, MOB, SEP, OTS) — código e significado configuráveis em Definições › «Método de mercado — coeficientes K» (ex.: TOF: LCZ localização · ACE acesso · DAG disponibilidade de água · DEN disponibilidade de energia · FRM forma · DIM dimensão · KAj ajustamento). No relatório, quadro Excel horizontal com fórmulas; as benfeitorias somam-se no mesmo quadro (valor pelo método + benfeitorias = valor total). «➕ Guardar na base de preços» a partir do valor usado.
- **ExPropria** (calculadora TOF): «📚 Escolher da base de preços» preenche o valor de referência e a fonte; «Gerir a base de preços».
- **periText** (medições e orçamento): botão 📚 em cada artigo — preenche o preço unitário (e a descrição e unidade, se vazias); grupo OBR por defeito.

## Motor
`comum/precos.js` (objeto `BP`: `rows`, `add`, `remove`, `merge`, `ler`, `guardar`, `gerir(grupo)`, `escolher(grupo, fn)`), copiado para as apps com `tools/sync_comum.py`.

## Cópia de segurança (v1.7)
- `BP.txt()` dá o texto do ficheiro da base e `BP.junta(o)` junta-o sem apagar nada. A cópia de segurança da app leva sempre a base de preços.

## Ligação da fonte (v1.6)
- A fonte pode levar a ligação no mesmo campo: «Nome https://…». Mostra-se ↗ para a abrir. O modelo de dados não muda, por isso as apps com motor anterior continuam a ler o ficheiro.

## Excel e grupos (v1.3)
- «Guardar em Excel»: folha «Base de preços» (uma linha por valor) e folha «Grupos».
- «Ler do Excel»: junta as linhas novas e atualiza o valor das iguais; nunca apaga. Ler duas vezes o mesmo ficheiro não muda nada. Grupo desconhecido passa a DIV, com aviso.
- «+ Grupo»: grupos novos criados pelo utilizador, guardados com a base.
- Aplicada no periText 1.52.

## Onde está aplicada
| App | Versão |
|---|---|
| AvaLias | 3.4.1 |
| ExPropria | 0.30 |
| periText | 1.46 (v1.5 na 1.69; v1.6 na 1.98) |
