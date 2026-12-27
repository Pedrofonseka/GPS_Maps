# Rotina de fotografias — v1.2 (2026-11-30)

**REGRA (22/11/2026): em TODAS as apps a rotina de fotos verifica se há fotografias repetidas** (ao juntar, no editor, na verificação antes de exportar e numa procura manual «Procurar fotografias repetidas» com eliminação das que sobram, ficando sempre pelo menos uma por grupo).

**REGRA (04/12/2026): a repetição assinala-se na própria miniatura em TODAS as apps** — moldura e faixa vermelha «⚠︎ Repetida — igual a …» sobre a cópia, com «🗑 Apagar» e «✓ Aceitar»; a cópia é a que surge depois na ordem do processo (a original não leva marca); «Aceitar» grava `dupOk` na foto, que deixa de ser assinalada e de contar nos avisos e na procura de repetidas; a janela da foto também tem «✓ aceitar» junto ao aviso. Aplicada: AvaLias 2.5.4, periText 1.40, ExPropria 0.24.

**REGRA (30/11/2026): uma só janela de foto em TODAS as apps** — tudo o que é sobre fotografias faz-se na janela que abre ao tocar numa foto:
- **folhear**: deslizar o dedo sobre a foto (esquerda = seguinte, direita = anterior), botões ◀ ▶ no topo e setas ← → no PC (fora das caixas de texto); também em ecrã inteiro; percorre relatório e reserva; a legenda grava-se ao mudar de foto;
- **legenda**, **✏️ Marcar (n)**, No relatório / Reserva, Rodar, Mover, Substituir, Eliminar;
- a foto mostra-se **com as marcas** (`fdOut`), como sai no relatório;
- **✏️ Marcar** passa a mesma foto a modo de desenho (rotina [marcas_fotos.md](marcas_fotos.md)): **o deslizar fica desligado** enquanto se marca (o dedo desenha); **✓ Concluir volta à janela da foto, na mesma foto** (variável `mkBack`), para continuar a folhear e marcar;
- o botão «✏️ Marcar» das miniaturas é um atalho: abre o modo de desenho e, ao concluir, também volta à janela da foto.
Testes mínimos: abrir a 2.ª foto → deslizar para a 3.ª e voltar; ✏️ Marcar → acrescentar seta → Concluir → volta à 2.ª com «Marcar (1)» e a imagem com a marca; atalho da grelha → Concluir → abre a janela dessa foto.

## Onde está aplicada
| App | Versão | Notas |
|---|---|---|
| Regi Anomalias | 0.14.2–0.16.0 | origem; 0.16.0 tem máximo de fotos por assunto (maxF/enforceMax) |
| ExPropria | 0.13.2–0.13.3 | máximo por parcela desde 0.13.3 |
| Relat_Anomalias | 1.0.0 | herdada do Regi 0.16.4 |
| Relatório de Peritagem (relat) | 1.19.0 | também nas «Imagens de contextualização» do processo (ponto 3.5), como assunto próprio `p.ctxA` (código IMG C.n); repetidas comparadas em todo o processo |
| FullTopics | 1.06–1.07 | assinaturas guardadas no registo da foto (store 'fotos') |
| AvaLias | 1.9 | aviso ao juntar/substituir (do relat); **verificação antes de gerar** e **«🔍 Procurar fotografias repetidas»** (todo o processo, reserva incluída) com eliminação; **Fototeca**: fotos tiradas na app marcadas (`fromCamera`, `libSaved`) até se guardarem no iPhone (partilha › «Guardar imagens»), com aviso na verificação |
| AvaLias (janela única) | 1.89.3 · 1.90.3 | deslizar/◀ ▶ (1.89.3); marcação integrada na janela da foto, regressa à mesma foto (1.90.3) |
| periText (janela única) | 1.35 | igual à AvaLias 1.90.3 (deslizar, ◀ ▶, setas, ✏️ Marcar na janela com regresso à mesma foto; janelas com altura máxima) |
| periText (procura manual) | 1.58 | «🔍 Procurar fotografias repetidas» nas Fotografias da situação e em 6 · Relatório; «Ver ›» da verificação final abre a lista; inclui reserva e imagens de contextualização; fica por defeito a que tem marcas, legenda ou está no relatório; «↶ Desfazer» |
| Regi Anomalias (janela única) | 0.18.3 | igual ao periText 1.35 |
| FullTopics (janela única) | 1.09 | a marcação já era dentro da janela (modo de desenho); acrescentado folhear (deslizar, ◀ ▶, setas) fora do modo de desenho e fora das revisões |
| ExPropria (janela única) | 0.19.2 · 0.20 | folhear nas fotos das parcelas (0.19.2); **✏️ Marcar nas fotos das parcelas** (0.20): marcas sobre o blob guardado (`fotoBlobM`, cache por marcas), saem no Word (fichas e capa) e nas pastas ZIP; rodar roda as marcas; substituir pergunta se mantém as marcas; miniatura com «✏️ n»; Concluir volta à janela da foto |
| AVA_Input | 2.88 | portada da FullTopics 1.07 (mesma base de código); fichas Word por verba e capa-mosaico usam só as fotos do relatório |

## 1. Fotografias em reserva
- Campo `sel` na meta da foto: ausente = no relatório; `sel:false` = reserva. Fotos antigas ficam no relatório sem migração.
- Helpers: `inRel(f)`, `relF(t)` (no relatório), `resF(t)` (reserva), `setSel(f,on)`.
- **Ordem**: as do relatório vêm sempre primeiro. `normFotos(t)` reordena **no próprio array** (splice), mantendo a ordem relativa; é chamado ao gravar (saveCurrent e savePhotoAndProcess), cobrindo importar, mover entre tópicos e desfazer.
- Numeração: `codePhoto(t,i)` só para as do relatório; a reserva aparece como «n-Reserva k» (`photoLbl`).
- Setas ◀ ▶ só trocam fotos do mesmo grupo.
- Interface: botão «✓ No relatório» / «＋ Usar no relatório» em cada miniatura e no editor; secção «Reserva — n fotografia(s) (não saem no relatório)» com cartões a tracejado; ações na seleção múltipla «＋ No relatório» e «→ Reserva»; contadores «n foto(s) +m reserva».
- **Saídas** (pré-visualização, PDF, Word, Excel, capa): só fotos do relatório. Forma mais segura: a função que devolve os tópicos para saída devolve cópias com `fotos: relF(t)`. Quem navegar a partir de avisos deve voltar a mapear para o tópico real (por id).
- Pasta/ZIP: reserva numa subpasta `Reserva/` com nomes `n-RES_001.jpg`; a estimativa de tamanho do ZIP conta-as.
- Verificações: «sem fotos no relatório» quando só há reserva; legendas em falta contam só as do relatório.

## 2. Substituir fotografia no editor
- Botões «📷 Substituir» (input dinâmico com `capture=environment`) e «🖼 Substituir da fototeca». O input é anexado ao body e removido depois (iOS).
- Mantém o **id**, a legenda e a posição; atualiza w/h, takenAt (EXIF), fromCamera/libSaved, rotation=0, `rev+1`.
- Se houver marcações, perguntar se se mantêm (Cancelar = remover).
- Guardar a legenda que está a ser escrita antes de substituir.
- Desfazer (offerUndo): repõe o registo antigo da foto e a meta antiga; `revoke(id)` para limpar o URL em cache.
- Depois de substituir, verificar repetidas e avisar.

## 3. Aviso automático de repetidas
- Assinatura: dHash 9×8 (+ cor média na FullTopics, `photoDHash` → `hex:rgb`); comparação `sigClose` (Hamming ≤4 e cor próxima). Na ExPropria/Regi: dHash simples e `hamm ≤ SAME(2)`.
- Critério extra: mesma proporção (±0,02) e, se ambas tiverem takenAt, a mesma hora — assim fotos em rajada não contam como repetidas.
- **Não guardar a assinatura na meta do processo** se for longa (a da FullTopics tem ~1,5 KB): guardar no registo da foto (`r.sig`, `r.sigRev=rev`) + cache em memória `id|rev`. Rodar ou substituir altera `rev` e obriga a recalcular.
- Cálculo em segundo plano (`fillSigs`, com bloqueio para não correr duas vezes): primeiro o tópico aberto, depois o resto do processo; no fim atualiza só as etiquetas no DOM (não re-renderiza, para não interromper a escrita).
- Comparação em **todo o processo** (apanha a mesma foto em tópicos diferentes).
- Avisos:
  1. ao importar da fototeca — alerta com a lista «1-IMG_001 = 1-IMG_004» (máx. 12 linhas); com a câmara não interrompe, só marca;
  2. etiqueta «⚠ repetida» na miniatura (title = com quais);
  3. no editor «⚠ Parece repetida de: …»;
  4. ao substituir;
  5. verificação antes de exportar: «n fotografia(s) repetida(s) no relatório» (só fotos do relatório), com atalho para corrigir.
- A procura manual de repetidas, se existir, passa a usar a mesma cache.

## 3A. Fototeca (fotos tiradas na app)
- Cada foto tirada com a câmara da app fica com `fromCamera:true, libSaved:false` até ser guardada na Fototeca do iPhone (folha de partilha › «Guardar imagens»; sem partilha, descarrega os ficheiros).
- Botão «💾 Guardar N foto(s) tirada(s) na app na Fototeca» e aviso na verificação antes de gerar — se a app perder os dados, as fotos não se perdem.
- Origem: AVA_Input; aplicada na AvaLias 1.9.

## 4. Máximo de fotos por assunto
- Ver [tamanho.md](tamanho.md): 2·4·6·8·9·10·sem limite, por defeito 6, excedentes para a reserva.

## 5. Testes mínimos (Playwright)
1. Importar 4 fotos com uma cópia → 1 alerta, 2 etiquetas visíveis.
2. Passar uma para a reserva → códigos 1-IMG_001…003 + «1-Reserva 1»; saídas com 3 fotos.
3. Repetida no relatório → aparece na verificação antes de exportar.
4. Word: nº de imagens em `word/media` = fotos do relatório (+ imagens fixas do modelo).
5. ZIP com `Reserva/`.
6. Substituir pela fototeca → rev+1, mesmo id; Desfazer → meta original.


## v1.4 — piso/zona, máximo por unidade e colunas (03/12/2026)
- **Piso / zona** em cada fotografia, em visto(s) (pode marcar várias), com «＋ Outra – definir» que acrescenta à lista. Lista por defeito: Localização, Vista geral, Frente, Frente/esquerda, Esquerda, Esquerda/posterior, Posterior, Posterior/direito, Direito/frente, Cave, RCh, 1 andar, 2 andar, 3 andar, Sótão, Varanda, Terraço.
- As zonas entram na **legenda** (Word, PDF, pasta): «IMG … – Frente, RCh – legenda»; a janela da foto mostra a legenda tal como sai.
- **↕ Ordenar as fotos por piso / zona** (pela ordem da lista; sem zona no fim; a reserva não mexe).
- **Máximo no relatório por unidade** (verba / situação / parcela): Padrão (o das Definições) ou outro valor; ao baixar, as excedentes passam à reserva; ao subir, propõe trazê-las da reserva.
- **Colunas da grelha no relatório: 1, 2, 3 ou 4**, escolhidas na própria secção das fotografias (ao lado de «Ordenar»).
- Onde está aplicada: AvaLias 2.4.1 · periText 1.38 · ExPropria 0.22 (no ExPropria o Word continua a agrupar por aspeto; a ordenação por zona vale dentro de cada aspeto).

**Etiquetas de zona (05/12/2026):** «Exterior» em 3.º lugar (a seguir a Vista geral) e «Interior» antes dos pisos; entram também nas listas personalizadas, salvo se o utilizador as retirou. Aplicado: AvaLias 2.5.7, periText 1.42, ExPropria 0.26.
