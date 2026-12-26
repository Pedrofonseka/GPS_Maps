# Capas do relatório Word — versão 1.2

Rotina comum às apps que geram relatório Word com capa (Relatório de Peritagem, AvaLias).

## Numeração — REGRA COMUM (periText, AvaLias, ExPropria e as apps que venham a ter capas)
Cada capa tem um número fixo, igual em todas as apps, e aparece na lista como «N · Nome»: **1** Mapa + fotos · **2** Uma imagem grande · **3** Grelha de fotos · **4** Só texto · **5** Título em destaque · **6** Fotografias e dados lado a lado · **7** Ficha técnica · **8** Faixa lateral · **9** Mosaico · **10** Carimbo técnico · **11** Tipográfica (só texto) · **12** Imagem e quadro. **0** = capa própria do modelo da app (ExPropria: quadro N_Ref). Capa nova → número seguinte; um número nunca é reutilizado.

**Capas com dados em 2 colunas (7, 9):** coluna esquerda = processo (Entidade/Solicitante · Contexto processual · Data da visita); coluna direita = Local · Parte 1 · Parte 2; Versão a toda a largura no fim.

**Fotografias da capa (AvaLias 1.59, periText 1.33.0):** sugeridas de todas as verbas (uma de cada por volta); no ecrã, cada lugar pode ser aceite (✓, fica fixo) ou trocado (↻, escolher outra); «🔀 Nova sugestão» baralha as não fixadas; o Word usa a mesma ordem (rel.capaF = fixadas, rel.capaSug = sugestão guardada). No periText a sugestão vem das imagens de contextualização (se houver) ou de todas as situações; «Trocar» mostra todas.

## Opções (lista `CAPAS`, campo `rel.capa`)
| Chave | Nome | Composição |
|---|---|---|
| `fotosLoc` | Mapa + fotos | mapa à largura + 3 ou 6 fotos; coordenadas; quadro de identificação |
| `destaque` | Uma imagem grande | uma imagem a toda a largura; quadro de identificação |
| `fotos` | Grelha de fotos | até 9 fotos (3 × 3); quadro de identificação |
| `nenhuma` | Só texto | quadro de identificação no **terço inferior** (por cima, o espaço onde estariam imagens) |
| `titulo` | Título em destaque | título grande, uma imagem, dados por baixo — **centrado em altura** |
| `colunas` | Fotografias e dados lado a lado | 2 colunas: até 6 miniaturas (4:3) à esquerda, dados à direita — **centrado em altura e largura** |
| `ficha` | Ficha técnica | faixa baixa com N_Ref e título, dados em caixas, 3 fotos — tudo num **caixilho**, centrado em altura |
| `faixa` | Faixa lateral | faixa vertical na cor do gabinete (toda a altura útil) com N_Ref e título ao alto; à direita uma fotografia, o título com um traço curto, a finalidade e os dados (1.1) |
| `mosaico` | Mosaico | uma fotografia grande (2/3) e duas pequenas empilhadas; N_Ref, título em destaque, filete e dados em 2 colunas — **centrado em altura** (1.1) |
| `tipo` | Tipográfica (só texto) | sem imagens: filete vertical grosso na cor do gabinete à esquerda; referência em grande e esbatida; título forte com traço curto; finalidade em itálico; dados em 2 colunas (etiqueta à direita, em cinzento; valor à esquerda de uma linha fina); centrada em altura (11) |
| `classica` | Imagem e quadro | modelo do utilizador (Ava_Conjuntos): imagem grande a toda a largura com moldura fina (localização/planta de implantação; sem mapa, a 1.ª fotografia); por baixo, quadro com limites — 1.ª linha o título (AvaLias: «Avaliação de Conjunto de Ativos» / «… de Ativo»), depois Solicitante · Endereço do local · «Relatório 1.01 / Datas:» com «Visita aos locais – Abril de 2026» e «Relatório – Junho de 2026» (mês e ano); letra **Calibri 11 normal** em todo o quadro (como no modelo; não segue a letra do gabinete); o quadro tem **sempre 4 linhas** (título, solicitante, endereço do local, versão e datas), com «—» no que faltar; centrada em altura (12) |
| `carimbo` | Carimbo técnico | folha de desenho com margem desenhada; título, finalidade e fotografia em cima; carimbo no canto inferior direito (referência, dados aos pares, versão, folha); linhas do carimbo com altura fixa (dupla se o texto for longo) para a capa ocupar exatamente a área útil (1.1) |

## Regras fixas
- Uma **linha de intervalo** entre o cabeçalho e a capa (todas as opções).
- Quadro de identificação: a 1.ª linha tem sempre **limite superior** (transição imagens → texto) e inferior.
- Centrar em altura / terço inferior: moldura = tabela de 1 célula com altura **exata** = área útil da página − linha de intervalo − folga de 1,3 cm (para a quebra de página não criar uma página em branco), `vAlign` center ou bottom. Área útil com margem superior de 4 cm: 23,2 cm (3 cm: 24,2 cm).
- Imagens: as de contextualização, se a app as tiver; senão, as das unidades (situações, verbas), baralhadas.
- Cada opção tem «👁 Ver» (pré-visualiza só a 1.ª página, com os dados do processo) e, na pré-visualização, «✓ Usar esta capa».

- A escolha da capa fica numa **secção própria «Capa»**, com o tipo escolhido no resumo da secção; os dados da capa ficam com os dados do processo.

## Testes mínimos
1. Gerar o Word com cada opção, converter para PDF (LibreOffice) e confirmar que a página 2 é o índice (sem página em branco).
2. «Lado a lado» com 2 e com 6 fotos: bloco centrado. «Só texto»: quadro no fundo da área útil.

## Onde está aplicada
| App | Versão |
|---|---|
| Relatório de Peritagem (relat) | 1.28.5 · Faixa lateral e Mosaico 1.31.1 · Carimbo técnico 1.31.2 |
| AvaLias (avalias) — fotos das verbas; título «Função – Relatório»; escolha em **Relatório › Capa** (secção própria, aberta), dados em Processo › R2 | 1.1.1 · Faixa lateral e Mosaico 1.46 · Carimbo técnico 1.47 |

**ExPropria 0.18.0–0.18.1:** «Estilo da capa» (Relatório › layout): 0 Modelo do gabinete (quadro N_Ref, por defeito; as capas 1–4 correspondem às opções «Imagem da capa» do modelo) · 5 Título em destaque · 6 Lado a lado · 7 Ficha técnica · 8 Faixa lateral · 9 Mosaico · 10 Carimbo técnico · 11 Tipográfica · 12 Imagem e quadro. Os dados vêm do quadro N_Ref já preenchido (uma ou várias parcelas; Finalidade em destaque, Versões em rodapé da capa) e da equipa do processo — «Perito(s)» ou, na arbitragem, «Árbitro(s)», com a função quando há mais de um. Imagens: fotografias marcadas «Capa», depois as outras; sem fotografias, o mapa. A capa substitui toda a página 1 do modelo; o índice continua na página 2.

**Sem lista de capas:** FullTopics (página de rosto com mapa), Regi e Revip (capa do modelo Word) — as capas novas entram quando essas apps passarem a ter escolha de capa.

## 13 e 14 — Esquadria (v1.3, AvaLias 1.71)
- **13 · ESF – Esquadria sem fotos**: esquadria (filete fino, mais grosso em baixo) com faixa de título — à esquerda o n.º do processo sobre a cor do gabinete; à direita entidade, título em negrito e, alinhado à direita em itálico, «Conjunto de N Ativos» (ou a designação do ativo, se for só um); linha escura por baixo da faixa. Quadro de dados em 2 colunas, rótulos pequenos em maiúsculas: Contexto processual | Local; Data da visita | Parte 1; Versão – data («V_1.00 – Novembro 2026») | Parte 2; Obs a toda a largura. No terço inferior da página.
- **14 · ECF – Esquadria com fotos**: igual e, logo por baixo da esquadria, até 3 fotografias (4:3) em mosaico — a largura da esquadria dividida em 3 partes iguais, encostadas; centrada na altura da página.
- Onde está aplicada: AvaLias 1.71, periText 1.47 (em vez de «Conjunto de N Ativos» sai o objeto de análise). Falta: ExPropria.
- periText 1.47 recebeu também a «Ficha técnica» (7) da AvaLias 3.12.29 (faixa com o tipo, ex.: «Peritagem», e «Relatório 01») e a «Tipográfica» (11) da AvaLias 3.12.150 (sem a referência interna).
