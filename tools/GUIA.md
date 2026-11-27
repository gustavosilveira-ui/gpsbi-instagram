# Guia editorial — Instagram @gps.bi

## Rotina semanal
- 3 posts por semana. **Teste a partir de 07/12/2026 (4 semanas): segunda, terça e quinta às 18h** (Insights do Instagram: seguidores mais ativos seg/ter/qui 18–21h). Até 05/12/2026: segunda, quarta e sexta às 10h.
- Stories no começo da noite; sábado 11h resumo; **domingo 19h story "prepare a semana"** (teste).
- **Publicação automática (desde 27/11/2026, sem Metricool):** a fila fica no Supabase gpsbi-contaazul, tabela `instagram.posts`, e a função `instagram-publicar` publica pela API oficial da Meta. Só entra na fila com status `aprovado` depois do "aprovado" do Gustavo para AQUELE lote. Nunca aprovar sozinho.
- A API só aceita JPEG: depois de gerar as artes, rodar `python tools/jpg.py posts/AAAA-MM` e commitar a pasta `jpg/`. Link usado na fila: `https://raw.githubusercontent.com/gustavosilveira-ui/gpsbi-instagram/main/jpg/AAAA-MM/arquivo.jpg`.
- Este repositório precisa continuar **público** (a Meta baixa as imagens por esse link). Por isso: nada de cliente aqui sem autorização por escrito.
- Sempre preencher `mediaAltText` (um por imagem).

## Pilares
- **Segunda, gestão financeira na prática:** fluxo de caixa, DRE, margem, capital de giro, inadimplência, precificação. Card único.
- **Quarta, BI e dados:** carrossel de 4 a 6 telas. Como um dashboard responde uma pergunta de negócio. Dados sempre fictícios.
- **Sexta, autoridade e bastidores:** visão do fundador, erros comuns vistos nos projetos (sem nomes), como a Gpsbi trabalha. Assinado "— Gustavo Silveira, fundador da Gpsbi".

## Regras (inegociáveis)
- Nenhum nome, dado, número ou print de cliente sem autorização por escrito.
- Não inventar estatísticas de mercado nem números "da Gpsbi". Usar exemplos claramente ilustrativos.
- Omie: falar "integração homologada", nunca "parceria".
- Não prometer resultado financeiro.
- Tom: direto, próximo, dono de PME como público. Português do Brasil. Frases curtas. No máximo 2–3 emojis por legenda.
- Legenda: gancho na 1ª linha, desenvolvimento curto, CTA (comentar, arrastar ou "link na bio"), de 5 a 7 hashtags, sempre incluindo #Gpsbi.

## Arte
- Gerador: `python3 tools/render.py tools/semanas/AAAA-MM-DD.json` (AAAA-MM-DD = segunda da semana). Leia o docstring de tools/render.py e use tools/semanas/_build.py como modelo (ele tem helpers de gráfico de linha, barras verticais e ranking).
- Marca: **só a seta** (sem escrever "Gpsbi"), já embutida no gerador. Seta colorida no tema claro, branca nos escuros.
- **Variar os modelos para o grid não ficar repetitivo** (decisão do Gustavo):
  - Segunda → tema `light` (fundo claro, destaque marca-texto ciano).
  - Quarta → carrossel tema `dark`: capa tipográfica; telas internas SEMPRE com um gráfico ilustrativo (linha, barras ou ranking) e a nota "Dados ilustrativos"; última tela (CTA) em `light`.
  - Sexta → tema `quote` (citação + assinatura do Gustavo).
- Números em formato brasileiro (vírgula decimal, R$).
- Sem fotos por enquanto (decisão do Gustavo em 01/10/2026).
- Paleta: Azul #071B33, Azul 2 #0B2545, Ciano #36E2C9, Branco #F6F9FC. Fonte Inter.
- Formato 1080x1350. Nome: `AAAA-MM-DD_tema.png`, carrossel `AAAA-MM-DD_tema-1.png`, `-2.png`...
- Depois de gerar, abrir cada PNG e conferir se há texto cortado, palavra solta numa linha ou sobreposição.

## Histórico de temas (não repetir; acrescentar a cada semana)
| Semana | Seg | Qua | Sex |
|---|---|---|---|
| 2026-10-05 | Lucro no papel não paga boleto (DRE x caixa) | 3 perguntas que um bom dashboard responde | Planilha não é o problema |
| 2026-10-12 | Você está financiando seu cliente (capital de giro / prazos) | O que um painel de contas a receber precisa mostrar | Todo projeto de BI começa sem nenhum gráfico |
| 2026-10-19 | Desconto de 10% pode exigir 50% a mais de vendas (desconto x margem) | O faturamento subiu. Você sabe por quê? (ticket, mix, desconto) | Cada área com seu número vira briga de planilha (alinhar indicadores) |
| 2026-10-26 | Sua empresa não é o seu cofrinho (pró-labore / separar PF e PJ) | Estoque parado é dinheiro parado (valor, giro, cobertura) | Painel que não entra na rotina vira só mais um link (adoção) |
| 2026-11-02 | Quanto você precisa vender só para empatar? (ponto de equilíbrio) | Seu cliente parou de comprar. Você percebeu? (ativos, queda, recompra) | Dashboard nenhum conserta um lançamento errado (qualidade do dado na origem) |

## Stories (desde 05/10/2026)
- **Stories não podem parar nunca** (decisão do Gustavo em 09/10/2026): toda semana com feed precisa ter os stories prontos junto. Ao preparar uma semana, confira também se as semanas anteriores já agendadas têm stories.
- 1 por dia útil + 1 no sábado; domingo sem story. Gerador: `python3 tools/stories.py AAAA-MM-DD` (adicione a semana no dict SEMANAS, siga o modelo de 2026-10-05).
- Seg 12h dica rápida (dark) · Ter 12h "Mito ou verdade?" (light) + 18h resposta (dark) · Qua 12h "Post novo no feed" com miniatura da capa do carrossel (dark) · Qui 12h termo da semana (light) · Sex 12h reflexão do Gustavo (quote) · Sáb 11h resumo da semana (light).
- Stories: tipo `story` na fila (sem legenda), só depois do "aprovado" do Gustavo.
- A API não coloca adesivos (enquete, pergunta, link); isso o Gustavo faz pelo app quando quiser.
