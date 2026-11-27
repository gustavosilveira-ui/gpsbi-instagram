"""Stories diários (1080x1920) do @gps.bi.
Uso: python3 tools/stories.py AAAA-MM-DD   (segunda da semana) -> gera posts/AAAA-MM/stories/*.png
Cada semana é um dict em SEMANAS: {arquivo: (tag, body_html)}.
Formato da semana: seg dica · ter mito-ou-verdade (pergunta 12h, resposta 18h) · qua chamada pro carrossel
· qui termo da semana · sex reflexão do Gustavo · sáb resumo da semana · dom nada.
"""
import os, sys, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from destaques import story
from render import ROOT
from playwright.sync_api import sync_playwright

def img(path, w=640):
    b = base64.b64encode(open(os.path.join(ROOT, path), "rb").read()).decode()
    return f'<img src="data:image/png;base64,{b}" style="width:{w}px;border-radius:28px;box-shadow:0 30px 80px rgba(0,0,0,.45);margin-top:60px">'

SEMANAS = {
 "2026-10-05": {
  "2026-10-05_story-dica": ("Dica rápida",
    '<div class=bar></div><h1>Antes de comemorar o <em>lucro</em> do mês…</h1>'
    '<p style="font-size:46px">…confere quanto dele <b>já entrou no caixa.</b></p>'
    '<p>Lucro é resultado. Caixa é o dinheiro que paga as contas amanhã.</p>'),
  "2026-10-06_story-mito-1": ("Mito ou verdade?",
    '<div class=bar></div><h1>"Se a empresa vende mais, o caixa <em>melhora.</em>"</h1>'
    '<p style="font-size:46px;margin-top:80px"><b>Mito ou verdade?</b></p><p>A resposta sai hoje às 18h 👀</p>'),
  "2026-10-06_story-mito-2": ("Resposta",
    '<div class=big style="font-size:150px;margin:0 0 30px">MITO.</div>'
    '<h2>Vender mais <em>a prazo</em> pode consumir caixa.</h2>'
    '<p>O fornecedor e a equipe são pagos antes de o cliente pagar você. Quanto mais cresce, mais dinheiro fica parado no meio do caminho.</p>'),
  "2026-10-07_story-post-novo": ("Post novo no feed",
    '<h2>3 perguntas que um bom dashboard responde em <em>10 segundos.</em></h2>'
    + '<div style="text-align:center">' + img("posts/2026-10/2026-10-07_dashboard-1.png", 560) + '</div>'
    '<p style="text-align:center">Toca no perfil e arrasta o carrossel ➡️</p>'),
  "2026-10-08_story-termo": ("Termo da semana",
    '<div class=bar></div><h1>Margem de <em>contribuição</em></h1>'
    '<p style="font-size:42px">Quanto sobra de cada venda depois dos custos e despesas <b>variáveis</b>.</p>'
    '<p>É ela que paga a estrutura fixa e, no fim, vira lucro. Produto que vende muito com margem baixa pode estar trabalhando contra você.</p>'),
  "2026-10-09_story-reflexao": ("Reflexão",
    '<h1 style="font-size:84px">Número não serve para assustar. Serve para <em>decidir antes</em> do problema aparecer.</h1>'
    '<div class=sign><b>Gustavo Silveira</b><span>fundador GPSBI</span></div>'),
  "2026-10-10_story-resumo": ("Resumo da semana",
    '<div class=bar></div><h1>Perdeu algum? <em>Tá no feed.</em></h1><div style="margin-top:56px">'
    '<div class=item><div class=ic>1</div><div><h3>Lucro no papel não paga boleto</h3><p>DRE x caixa</p></div></div>'
    '<div class=item><div class=ic>2</div><div><h3>3 perguntas de um bom dashboard</h3><p>Caixa, margem e desvio</p></div></div>'
    '<div class=item><div class=ic>3</div><div><h3>Planilha não é o problema</h3><p>Decidir no escuro é</p></div></div>'
    '</div><p>Bom fim de semana! 👋</p>'),
 },
}

SEMANAS["extra-2026-10-03"] = {
  "2026-10-03_story-vem-ai": ("A partir de segunda",
    '<div class=bar></div><h1>Toda semana, conteúdo para <em>decidir melhor.</em></h1><div style="margin-top:56px">'
    '<div class=item><div class=ic>S</div><div><h3>Segunda</h3><p>Gestão financeira na prática</p></div></div>'
    '<div class=item><div class=ic>Q</div><div><h3>Quarta</h3><p>BI e dados, em carrossel</p></div></div>'
    '<div class=item><div class=ic>S</div><div><h3>Sexta</h3><p>Bastidores e visão de quem vive os projetos</p></div></div>'
    '</div><p>E stories todo dia. <b>Ativa as notificações</b> 🔔</p>'),
  "2026-10-04_story-pergunta": ("Pergunta de domingo",
    '<h1>Você sabe quanto vai ter em <em>caixa</em> daqui a 30&nbsp;dias?</h1>'
    '<p style="font-size:44px;margin-top:60px">Se a resposta foi "mais ou menos"…</p>'
    '<p><b>Amanhã às 10h</b> tem post sobre isso no feed. 👀</p>'),
}

SEMANAS["2026-10-19"] = {
  "2026-10-19_story-dica": ("Dica rápida",
    '<div class=bar></div><h1>Vai dar <em>desconto?</em> Peça algo em&nbsp;troca.</h1>'
    '<p style="font-size:46px">Pagamento à vista, <b>pedido maior</b> ou prazo menor.</p>'
    '<p>Desconto sem contrapartida sai direto da sua margem.</p>'),
  "2026-10-20_story-mito-1": ("Mito ou verdade?",
    '<div class=bar></div><h1>"Dar desconto aumenta o lucro, porque a gente <em>vende&nbsp;mais.</em>"</h1>'
    '<p style="font-size:46px;margin-top:80px"><b>Mito ou verdade?</b></p><p>A resposta sai hoje às 18h 👀</p>'),
  "2026-10-20_story-mito-2": ("Resposta",
    '<div class=big style="font-size:150px;margin:0 0 30px">MITO.</div>'
    '<h2>Desconto reduz o que <em>sobra</em> de cada&nbsp;venda.</h2>'
    '<p>Se o volume não crescer o bastante para compensar, o faturamento sobe e <b>o lucro cai.</b> A&nbsp;conta completa está no post de segunda.</p>'),
  "2026-10-21_story-post-novo": ("Post novo no feed",
    '<h2>O faturamento subiu.<br>Você sabe <em>por&nbsp;quê?</em></h2>'
    + '<div style="text-align:center">' + img("posts/2026-10/2026-10-21_vendas-1.png", 560) + '</div>'
    '<p style="text-align:center">Toca no perfil e arrasta o carrossel ➡️</p>'),
  "2026-10-22_story-termo": ("Termo da semana",
    '<div class=bar></div><h1>Ticket <em>médio</em></h1>'
    '<p style="font-size:42px">Faturamento do período dividido pelo <b>número de vendas.</b></p>'
    '<p>Sozinho diz pouco. Ao lado do número de pedidos, mostra se você cresceu vendendo para mais gente ou vendendo mais para cada&nbsp;um.</p>'),
  "2026-10-23_story-reflexao": ("Reflexão",
    '<h1 style="font-size:84px">Antes de discutir o&nbsp;número, combine <em>o&nbsp;que ele&nbsp;mede.</em></h1>'
    '<div class=sign><b>Gustavo Silveira</b><span>fundador GPSBI</span></div>'),
  "2026-10-24_story-resumo": ("Resumo da semana",
    '<div class=bar></div><h1>Perdeu algum? <em>Tá no feed.</em></h1><div style="margin-top:56px">'
    '<div class=item><div class=ic>1</div><div><h3>Desconto de 10% pode exigir 50%&nbsp;a&nbsp;mais de vendas</h3><p>Desconto e margem</p></div></div>'
    '<div class=item><div class=ic>2</div><div><h3>O faturamento subiu. Por quê?</h3><p>Ticket, mix e desconto</p></div></div>'
    '<div class=item><div class=ic>3</div><div><h3>Cada área com seu número</h3><p>Primeiro, alinhar o que cada indicador mede</p></div></div>'
    '</div><p>Bom fim de semana! 👋</p>'),
}

SEMANAS["2026-10-12"] = {
  "2026-10-12_story-dica": ("Dica rápida",
    '<div class=bar></div><h1>Vai aumentar o&nbsp;prazo do <em>cliente?</em></h1>'
    '<p style="font-size:46px">Pergunta antes: <b>quem paga esses dias a&nbsp;mais?</b></p>'
    '<p>Quase sempre é o seu caixa. Prazo maior para receber precisa vir com prazo maior para&nbsp;pagar.</p>'),
  "2026-10-13_story-mito-1": ("Mito ou verdade?",
    '<div class=bar></div><h1>"Cliente que atrasa mas sempre paga <em>não é&nbsp;problema.</em>"</h1>'
    '<p style="font-size:46px;margin-top:80px"><b>Mito ou verdade?</b></p><p>A resposta sai hoje às 18h 👀</p>'),
  "2026-10-13_story-mito-2": ("Resposta",
    '<div class=big style="font-size:150px;margin:0 0 30px">MITO.</div>'
    '<h2>Cada dia de atraso é o seu caixa <em>financiando</em> o&nbsp;cliente.</h2>'
    '<p>E atraso que vira hábito costuma crescer. Por isso vale acompanhar <b>por faixa de atraso</b>, não só o total em&nbsp;aberto.</p>'),
  "2026-10-14_story-post-novo": ("Post novo no feed",
    '<h2>O que um painel de contas a receber <em>precisa&nbsp;mostrar.</em></h2>'
    + '<div style="text-align:center">' + img("posts/2026-10/2026-10-14_contas-a-receber-1.png", 560) + '</div>'
    '<p style="text-align:center">Toca no perfil e arrasta o carrossel ➡️</p>'),
  "2026-10-15_story-termo": ("Termo da semana",
    '<div class=bar></div><h1>Prazo médio de <em>recebimento</em></h1>'
    '<p style="font-size:42px">Quantos dias, em média, você leva para <b>receber depois de&nbsp;vender.</b></p>'
    '<p>Comparado ao prazo médio de pagamento, mostra por quanto tempo o seu caixa banca a&nbsp;operação.</p>'),
  "2026-10-16_story-reflexao": ("Reflexão",
    '<h1 style="font-size:84px">Painel bom não é o&nbsp;mais bonito. É o que responde <em>a&nbsp;pergunta que você&nbsp;tem.</em></h1>'
    '<div class=sign><b>Gustavo Silveira</b><span>fundador GPSBI</span></div>'),
  "2026-10-17_story-resumo": ("Resumo da semana",
    '<div class=bar></div><h1>Perdeu algum? <em>Tá no feed.</em></h1><div style="margin-top:56px">'
    '<div class=item><div class=ic>1</div><div><h3>Você está financiando seu&nbsp;cliente</h3><p>Capital de giro e prazos</p></div></div>'
    '<div class=item><div class=ic>2</div><div><h3>Painel de contas a&nbsp;receber</h3><p>Atraso, concentração e tendência</p></div></div>'
    '<div class=item><div class=ic>3</div><div><h3>Todo projeto de BI começa sem&nbsp;gráfico</h3><p>Primeiro, as decisões</p></div></div>'
    '</div><p>Bom fim de semana! 👋</p>'),
}

SEMANAS["2026-10-26"] = {
  "2026-10-26_story-dica": ("Dica rápida",
    '<div class=bar></div><h1>Defina um <em style="white-space:nowrap">pró-labore</em> e pague no mesmo dia, todo&nbsp;mês.</h1>'
    '<p style="font-size:46px">Como se fosse <b>o salário de qualquer&nbsp;pessoa</b> do&nbsp;time.</p>'
    '<p>Tirar do caixa "quando precisa" esconde se a empresa dá lucro de&nbsp;verdade.</p>'),
  "2026-10-27_story-mito-1": ("Mito ou verdade?",
    '<div class=bar></div><h1>"Se a empresa é minha, o dinheiro do caixa <em>também&nbsp;é.</em>"</h1>'
    '<p style="font-size:46px;margin-top:80px"><b>Mito ou verdade?</b></p><p>A resposta sai hoje às 18h 👀</p>'),
  "2026-10-27_story-mito-2": ("Resposta",
    '<div class=big style="font-size:150px;margin:0 0 30px">MITO.</div>'
    '<h2>O caixa é da empresa. O&nbsp;seu é o <em style="white-space:nowrap">pró-labore.</em></h2>'
    '<p>Misturar as contas faz o resultado parecer melhor ou pior do que é, e <b>tira a sua base para&nbsp;decidir.</b> Mais no post de&nbsp;segunda.</p>'),
  "2026-10-28_story-post-novo": ("Post novo no feed",
    '<h2>Estoque parado é <em>dinheiro&nbsp;parado.</em></h2>'
    + '<div style="text-align:center">' + img("posts/2026-10/2026-10-28_estoque-1.png", 560) + '</div>'
    '<p style="text-align:center">Toca no perfil e arrasta o carrossel ➡️</p>'),
  "2026-10-29_story-termo": ("Termo da semana",
    '<div class=bar></div><h1>Giro de <em>estoque</em></h1>'
    '<p style="font-size:42px">Quantas vezes o estoque se renova no período: <b>custo do que foi vendido ÷ estoque&nbsp;médio.</b></p>'
    '<p>Giro baixo quer dizer dinheiro parado na prateleira, esperando virar&nbsp;venda.</p>'),
  "2026-10-30_story-reflexao": ("Reflexão",
    '<h1 style="font-size:84px">O melhor painel é o que alguém abre <em>toda&nbsp;semana</em> para&nbsp;decidir.</h1>'
    '<div class=sign><b>Gustavo Silveira</b><span>fundador GPSBI</span></div>'),
  "2026-10-31_story-resumo": ("Resumo da semana",
    '<div class=bar></div><h1>Perdeu algum? <em>Tá no feed.</em></h1><div style="margin-top:56px">'
    '<div class=item><div class=ic>1</div><div><h3>Sua empresa não é o seu&nbsp;cofrinho</h3><p>Pró-labore e contas separadas</p></div></div>'
    '<div class=item><div class=ic>2</div><div><h3>Estoque parado é dinheiro&nbsp;parado</h3><p>Valor, giro e cobertura</p></div></div>'
    '<div class=item><div class=ic>3</div><div><h3>Painel que não entra na&nbsp;rotina</h3><p>Quem olha, quando e para quê</p></div></div>'
    '</div><p>Bom fim de semana! 👋</p>'),
}

SEMANAS["2026-11-02"] = {
  "2026-11-02_story-dica": ("Dica rápida",
    '<div class=bar></div><h1>Descubra seu <em>ponto de&nbsp;equilíbrio</em> em uma&nbsp;conta.</h1>'
    '<p style="font-size:46px"><b>Despesas fixas do mês ÷ margem de contribuição&nbsp;(%).</b></p>'
    '<p>O resultado é quanto você precisa faturar só para empatar. A partir daí, cada venda começa a deixar&nbsp;lucro.</p>'),
  "2026-11-03_story-mito-1": ("Mito ou verdade?",
    '<div class=bar></div><h1>"Faturou mais do que as despesas fixas? Então <em>deu&nbsp;lucro.</em>"</h1>'
    '<p style="font-size:46px;margin-top:80px"><b>Mito ou verdade?</b></p><p>A resposta sai hoje às 18h 👀</p>'),
  "2026-11-03_story-mito-2": ("Resposta",
    '<div class=big style="font-size:150px;margin:0 0 30px">MITO.</div>'
    '<h2>Antes, cada venda paga os <em>custos&nbsp;variáveis.</em></h2>'
    '<p>Só o que sobra depois disso paga o fixo. Por isso o ponto de equilíbrio costuma ficar bem acima das despesas fixas. <b>A conta completa está no post de&nbsp;segunda.</b></p>'),
  "2026-11-04_story-post-novo": ("Post novo no feed",
    '<h2>Seu cliente parou de comprar. <em>Você&nbsp;percebeu?</em></h2>'
    + '<div style="text-align:center">' + img("posts/2026-11/2026-11-04_clientes-1.png", 560) + '</div>'
    '<p style="text-align:center">Toca no perfil e arrasta o carrossel ➡️</p>'),
  "2026-11-05_story-termo": ("Termo da semana",
    '<div class=bar></div><h1>Taxa de <em>recompra</em></h1>'
    '<p style="font-size:42px">Percentual dos clientes que <b>voltam a comprar</b> dentro de um&nbsp;período.</p>'
    '<p>Se ela cai, você passa a depender cada vez mais de cliente novo só para manter o&nbsp;mesmo&nbsp;faturamento.</p>'),
  "2026-11-06_story-reflexao": ("Reflexão",
    '<h1 style="font-size:84px">O painel mostra o que foi lançado. <em>Não o que deveria ter&nbsp;sido.</em></h1>'
    '<div class=sign><b>Gustavo Silveira</b><span>fundador GPSBI</span></div>'),
  "2026-11-07_story-resumo": ("Resumo da semana",
    '<div class=bar></div><h1>Perdeu algum? <em>Tá no feed.</em></h1><div style="margin-top:56px">'
    '<div class=item><div class=ic>1</div><div><h3>Quanto vender só para&nbsp;empatar?</h3><p>Ponto de equilíbrio</p></div></div>'
    '<div class=item><div class=ic>2</div><div><h3>Seu cliente parou de&nbsp;comprar</h3><p>Ativos, queda e recompra</p></div></div>'
    '<div class=item><div class=ic>3</div><div><h3>Dashboard não conserta lançamento&nbsp;errado</h3><p>Qualidade do dado na origem</p></div></div>'
    '</div><p>Bom fim de semana! 👋</p>'),
}

SEMANAS["2026-11-30"] = {
  "2026-11-30_story-dica": ("Dica rápida",
    '<div class=bar></div><h1>Separe as vendas de novembro em <em>duas&nbsp;colunas.</em></h1>'
    '<p style="font-size:46px"><b>Já entrou na conta</b> e <b>ainda vai&nbsp;vencer.</b></p>'
    '<p>Compare com o que você paga nas próximas 4 semanas. Esse retrato mostra se dezembro vai ser tranquilo ou&nbsp;apertado.</p>'),
  "2026-12-01_story-mito-1": ("Mito ou verdade?",
    '<div class=bar></div><h1>"Fechou a venda? Então o dinheiro <em>já&nbsp;é&nbsp;seu.</em>"</h1>'
    '<p style="font-size:46px;margin-top:80px"><b>Mito ou verdade?</b></p><p>A resposta sai hoje às 18h 👀</p>'),
  "2026-12-01_story-mito-2": ("Resposta",
    '<div class=big style="font-size:150px;margin:0 0 30px">MITO.</div>'
    '<h2>Pedido é <em>promessa.</em> Dinheiro é o que entra na&nbsp;conta.</h2>'
    '<p>Entre a venda e o recebimento ainda vêm a nota, o prazo e o risco de atraso. <b>O caixa só conta o que já&nbsp;entrou.</b></p>'),
  "2026-12-02_story-post-novo": ("Post novo no feed",
    '<h2>13º, férias e janeiro: seu caixa <em>aguenta?</em></h2>'
    + '<div style="text-align:center">' + img("posts/2026-12/2026-12-02_dezembro-1.png", 560) + '</div>'
    '<p style="text-align:center">Toca no perfil e arrasta o carrossel ➡️</p>'),
  "2026-12-03_story-termo": ("Termo da semana",
    '<div class=bar></div><h1>Capital de <em>giro</em></h1>'
    '<p style="font-size:42px">O dinheiro que a empresa precisa ter para <b>pagar antes de&nbsp;receber.</b></p>'
    '<p>Quanto maior o prazo que você dá ao cliente e menor o que recebe do fornecedor, mais capital de giro a operação&nbsp;consome.</p>'),
  "2026-12-04_story-reflexao": ("Reflexão",
    '<h1 style="font-size:84px">Clareza não elimina o problema. <em>Mas tira o&nbsp;susto.</em></h1>'
    '<div class=sign><b>Gustavo Silveira</b><span>fundador da Gpsbi</span></div>'),
  "2026-12-05_story-resumo": ("Resumo da semana",
    '<div class=bar></div><h1>Perdeu algum? <em>Tá no feed.</em></h1><div style="margin-top:56px">'
    '<div class=item><div class=ic>1</div><div><h3>Vendeu bem e o caixa não&nbsp;acompanhou?</h3><p>Os 4 momentos do dinheiro</p></div></div>'
    '<div class=item><div class=ic>2</div><div><h3>13º, férias e janeiro: seu caixa&nbsp;aguenta?</h3><p>Projeção de caixa</p></div></div>'
    '<div class=item><div class=ic>3</div><div><h3>O painel do caixa da minha&nbsp;família</h3><p>Visão do fundador</p></div></div>'
    '</div><p>Bom fim de semana! 👋</p>'),
}

SEMANAS["2026-11-27_teste"] = {
  "2026-11-27_story-segunda": ("Segunda no feed",
    '<div class=bar></div><h1>Vendeu bem e o caixa <em>não&nbsp;acompanhou?</em></h1>'
    '<p style="font-size:46px">Segunda, às 10h, tem post novo explicando o <b>porquê.</b></p>'
    '<p>Ativa as notificações do @gps.bi para não perder 🔔</p>'),
}

SEMANAS["vagas-2026-11-09"] = {
  "2026-11-09_story-vaga-faturamento": ("Estamos contratando",
    '<div class=bar></div><h1>Bora fazer o fiscal <em>girar?</em></h1>'
    '<p style="font-size:46px">Vaga para <b>Assistente Financeiro(a) e de Faturamento</b> no Financeiro 360 · Apoio&nbsp;Fiscal.</p>'
    '<p>NF-e, NFS-e, contas a receber e conciliação, junto com a contabilidade de cada&nbsp;cliente.</p>'
    '<p style="font-size:44px;margin-top:70px">Manda seu currículo para<br><b style="color:var(--acc-mail,inherit)">vagas@gpsbi.com.br</b> 👀</p>'),
  "2026-11-09_story-vaga-assistente": ("Estamos contratando",
    '<div class=bar></div><h1>Tem olho bom pra <em>número?</em></h1>'
    '<p style="font-size:46px">Vaga para <b>Assistente Financeiro(a)</b> no Financeiro&nbsp;360.</p>'
    '<p>Contas a pagar e a receber, conciliação bancária, fluxo de caixa e fechamento&nbsp;mensal.</p>'
    '<p style="font-size:44px;margin-top:70px">Manda seu currículo para<br><b style="color:var(--acc-mail,inherit)">vagas@gpsbi.com.br</b> 👀</p>'),
}

if __name__ == "__main__":
    semana = sys.argv[1]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for f, (tag, body) in SEMANAS[semana].items():
            out = os.path.join(ROOT, "posts", f[:7], "stories"); os.makedirs(out, exist_ok=True)
            theme = "quote" if "reflexao" in f else "light" if any(k in f for k in ("mito-1", "termo", "resumo", "vem-ai", "vaga-assistente")) else "dark"
            pg.set_content(story(tag, body, theme)); pg.wait_for_timeout(150)
            pg.screenshot(path=os.path.join(out, f + ".png")); print(f)
        b.close()
