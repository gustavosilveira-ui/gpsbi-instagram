"""Semana 30/11 a 05/12/2026. Uso: python tools/semanas/_build_2026-11-30.py && python tools/render.py tools/semanas/2026-11-30.json"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from _build import line, hbars, vbars, SW
NOTE = '<div class=note>Dados ilustrativos</div>'
S = [
 {"file": "2026-11-30_quatro-momentos", "tag": "Gestão financeira", "theme": "light", "body":
  '<div class=bar></div><h1>Vendeu bem e o caixa <em>não&nbsp;acompanhou?</em></h1>'
  '<p>O dinheiro passa por <b>4 momentos</b>: pedido, faturamento, vencimento e recebimento.</p>'
  '<p>Só o último paga salário e fornecedor. Vender a prazo e pagar à vista é <b>descompasso de&nbsp;prazo</b>, não falta de&nbsp;venda.</p>'},
 {"file": "2026-12-02_dezembro-1", "tag": "BI na prática", "foot": SW, "body":
  '<div class=bar></div><h1>13º, férias e janeiro: seu caixa <em>aguenta?</em></h1>'
  '<p>Dezembro é o mês em que mais sai dinheiro de uma vez. <b>Três perguntas</b> para responder&nbsp;hoje.</p>'},
 {"file": "2026-12-02_dezembro-2", "tag": "Pergunta 1", "foot": SW, "body":
  '<div class=num>01</div><h2>Quanto sai <em>a mais</em> em&nbsp;dezembro?</h2>'
  + vbars([("out", 52, "R$ 80k", False), ("nov", 54, "R$ 82k", False), ("dez", 92, "R$ 140k", True), ("jan", 66, "R$ 100k", False)]) + NOTE},
 {"file": "2026-12-02_dezembro-3", "tag": "Pergunta 2", "foot": SW, "body":
  '<div class=num>02</div><h2>Em que semana o caixa fica <em>mais&nbsp;baixo?</em></h2>'
  '<div class=chart>' + line([58, 46, 31, 12, -4, 9, 20], ["hoje", "", "15/dez", "", "5/jan", "", "30/jan"], zero=0, fmt="R$ {}k") + '</div>' + NOTE},
 {"file": "2026-12-02_dezembro-4", "tag": "Pergunta 3", "foot": SW, "body":
  '<div class=num>03</div><h2>O que <em>vence</em> em&nbsp;janeiro?</h2>'
  + hbars([("Impostos", 88, "R$ 18k", True), ("Férias", 60, "R$ 12k", False), ("Fornecedores", 45, "R$ 9k", False), ("IPTU", 25, "R$ 5k", False)]) + NOTE},
 {"file": "2026-12-02_dezembro-5", "tag": "Próximo passo", "theme": "light", "body":
  '<div class=bar></div><h1>Seu caixa de janeiro já está <em>no&nbsp;papel?</em></h1>'
  '<p>A Gpsbi projeta o caixa <b>semana a semana</b> para você decidir antes do aperto, não&nbsp;depois.</p>'
  '<div><span class=pill>Fale com a gente · link na bio</span></div>'},
 {"file": "2026-12-04_caixa-da-familia", "tag": "Visão do fundador", "theme": "quote", "body":
  '<h1>O primeiro painel que eu fiz foi o do <em>caixa da minha&nbsp;família.</em></h1>'
  '<p>Foi ali que eu aprendi: <b>clareza diminui o medo.</b> É isso que a gente leva para cada empresa que&nbsp;acompanha.</p>'
  '<div class=sign><b>Gustavo Silveira</b><span>fundador da Gpsbi</span></div>'},
]
json.dump(S, open(os.path.join(D, "2026-11-30.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S), "slides")
