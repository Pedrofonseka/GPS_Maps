# Teste de regressão — AvaLias

Processo-modelo com 6 verbas (moradia com a ficha completa, loja não visitada, terreno TOF, terreno TAC, veículo, móveis), presenças com contactos, documentação, desconformidades e notas de vistoria.

O teste:
1. abre todas as vistas da app e todos os módulos de cada verba e procura erros e valores estranhos (NaN, undefined, …);
2. gera o Word do relatório e o Word das notas de vistoria (e um processo vazio);
3. compara o texto com a referência (`ref_relatorio.txt`, `ref_notas.txt`) e mostra as diferenças.

```
python3 tests/avalias/run.py            # correr e comparar
python3 tests/avalias/run.py --aceitar  # depois de rever as diferenças, gravar como nova referência
```
Corre-se antes de cada publicação. Diferenças esperadas (o que se alterou de propósito) aceitam-se; as outras são estragos a corrigir.
O Word gerado fica em `tests/avalias/out/relatorio.docx` (pasta ignorada pelo git).
