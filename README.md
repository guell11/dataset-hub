# CodeAtelier pt-BR — Dataset v3

Dataset de **6.400 exemplos em JSONL** para treinar um modelo que escreve front-end
de verdade em português.

A ideia central: cada código vem em **dois prompts** para o mesmo resultado —

- **Prompt hiper detalhado** com think reduzido (o usuário define tudo, o modelo executa);
- **Prompt simples** (tipo “faz uma landing page bonita”) com think maior, planejando
  cada microdetalhe até o resultado final.

## Hub de exemplos

Abra o `index.html` (ou ative o GitHub Pages na raiz do repositório) para navegar
pelos **1.972 HTMLs** do dataset, indexados por categoria, com busca e
pré-visualização interativa de cada exemplo.

## Arquivos JSONL

| Arquivo | Linhas | Conteúdo |
| --- | ---: | --- |
| `dataset-v3-frontend-pares.jsonl` | 3.900 | Pares front-end: motions, landing pages, painéis, jogos 3D/2D, Three.js, histórias, hiper-realismo, ASCII, mapas |
| `dataset2-conversas-1000.jsonl` | 1.000 | Conversas pt-BR com personalidade |
| `contexto-longo-agulha-500.jsonl` | 500 | Agulha no palheiro (contexto longo) |
| `planejamento-frontier-600.jsonl` | 600 | Planejamento e decomposição estilo frontier |
| `matematica-complexa-400.jsonl` | 400 | Matemática complexa com think longo conferido |
| `dataset-completo.jsonl` | 6.400 | Tudo junto |

> Os JSONL grandes (pares e completo) passam de 100 MB: use **Git LFS** ou
> publique-os como assets de uma Release.

## Régua de qualidade

Exemplo mediano contamina o modelo final. Cada HTML foi renderizado em tela larga
e estreita, sem sobreposição, sem CDN, com SVG à altura do design, e avaliado por
um avaliador separado antes de entrar. Zero erros de validação no fechamento.

## Regenerar o índice

```bash
python3 gerar-index.py   # relê htmls/ e reescreve o index.html
```
