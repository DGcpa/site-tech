# -*- coding: utf-8 -*-
import json

produtos = [
    dict(
        id="poco-x8-pro",
        posicao="🥇 1º Lugar",
        etiqueta_class="potente",
        etiqueta_text="🚀 Mais Potente",
        estrelas="⭐⭐⭐⭐⭐",
        nota="9,8/10",
        nota_valor="9.8",
        img="imagens/pocox8pro.jpg",
        alt="Poco X8 Pro 512GB",
        nome="Poco X8 Pro 512GB",
        why=[
            "O Poco X8 Pro é uma das melhores opções para quem procura um smartphone de alto desempenho sem precisar investir em um modelo topo de linha. Equipado com o processador MediaTek Dimensity 8500-Ultra, ele entrega excelente desempenho em praticamente qualquer situação, desde o uso diário até jogos exigentes e multitarefa pesada.",
            "Outro grande destaque é a tela AMOLED de 120 Hz, que oferece cores vibrantes, excelente nível de brilho e uma navegação extremamente fluida. Assistir vídeos, navegar nas redes sociais ou jogar torna-se uma experiência muito agradável. A bateria de 6.500 mAh também merece destaque, pois proporciona autonomia suficiente para um dia inteiro de uso intenso, enquanto o carregamento rápido de 100 W reduz significativamente o tempo de espera na tomada.",
            "Embora o conjunto de câmeras seja competente para fotos e vídeos do dia a dia, o foco principal deste modelo está no desempenho. Se sua prioridade é fotografia profissional, existem concorrentes que entregam resultados um pouco melhores nessa categoria. Em compensação, poucos aparelhos oferecem tanta potência pelo mesmo preço.",
            "De forma geral, o Poco X8 Pro é uma excelente escolha para quem busca velocidade, ótima tela, bateria de longa duração e muitos anos de desempenho consistente. É um smartphone especialmente indicado para gamers, usuários exigentes e pessoas que desejam um aparelho preparado para acompanhar as próximas atualizações do Android.",
        ],
        pros=["Processador MediaTek Dimensity 8500-Ultra", "Tela AMOLED de 120 Hz", "Bateria de 6.500 mAh", "Carregamento rápido de 100 W"],
        cons=["Pode ser mais caro que concorrentes", "Foco maior em desempenho do que em câmera"],
        indicado="Ideal para gamers e usuários que buscam máxima performance e velocidade sem travamentos.",
        link="https://meli.la/2n6qkMY",
    ),
    dict(
        id="poco-x7-pro",
        posicao="🥈 2º Lugar",
        etiqueta_class="alternativa",
        etiqueta_text="⭐ Ótima Alternativa",
        estrelas="⭐⭐⭐⭐⭐",
        nota="9,6/10",
        nota_valor="9.6",
        img="imagens/pox7pro.jpg",
        alt="Poco X7 Pro 5G",
        nome="Poco X7 Pro 5G 12GB RAM",
        why=[
            "O Poco X7 Pro é uma excelente opção para quem procura um smartphone moderno, rápido e com ótimo custo-benefício. Equipado com o processador MediaTek Dimensity 8400-Ultra, ele entrega desempenho de sobra para o uso diário, jogos, redes sociais e multitarefa, mantendo boa fluidez mesmo com vários aplicativos abertos ao mesmo tempo.",
            "A tela AMOLED de 120 Hz é um dos grandes destaques do aparelho, oferecendo imagens nítidas, cores vibrantes e uma experiência muito mais agradável para assistir vídeos, navegar na internet ou jogar. Outro ponto forte é a bateria de 6.000 mAh, que proporciona excelente autonomia e permite utilizar o smartphone durante um dia inteiro sem preocupações. Quando chega a hora de recarregar, a tecnologia de carregamento rápido de 90 W reduz bastante o tempo na tomada.",
            "Além do ótimo desempenho, o Poco X7 Pro também oferece certificação IP68, garantindo maior resistência à água e poeira, um recurso normalmente encontrado em aparelhos mais caros. O conjunto de câmeras entrega boas fotos em ambientes bem iluminados e resultados satisfatórios para a maioria dos usuários, embora não seja seu principal diferencial.",
            "No geral, o Poco X7 Pro é uma escolha muito equilibrada para quem deseja um smartphone potente, com excelente tela, bateria de longa duração e recursos modernos, sem precisar investir em um modelo topo de linha. É especialmente indicado para usuários que buscam desempenho, durabilidade e um dos melhores custos-benefício da categoria.",
        ],
        pros=["Processador MediaTek Dimensity 8400-Ultra", "Tela AMOLED de 120 Hz com excelente qualidade", "Bateria de 6.000 mAh", "Carregamento rápido de 90 W", "Certificação IP68 contra água e poeira"],
        cons=["Câmeras não são o principal destaque", "Interface pode não agradar todos os usuários"],
        indicado="É uma excelente opção para quem procura um smartphone moderno, rápido e com ótimo custo-benefício.",
        link="https://meli.la/1jCrAnY",
    ),
    dict(
        id="galaxy-a36",
        posicao="🥉 3º Lugar",
        etiqueta_class="vendido",
        etiqueta_text="🔥 Mais Vendido",
        estrelas="⭐⭐⭐⭐⭐",
        nota="9,4/10",
        nota_valor="9.4",
        img="imagens/galaxya36.jpg",
        alt="Samsung Galaxy A36 5G",
        nome="Samsung Galaxy A36 5G 256GB 8GB RAM",
        why=[
            "O Samsung Galaxy A36 5G é uma excelente opção para quem procura um smartphone equilibrado, confiável e preparado para vários anos de uso. Equipado com o processador Snapdragon 6 Gen 3 e 8 GB de memória RAM, ele oferece ótimo desempenho para redes sociais, vídeos, estudos, trabalho e até jogos, mantendo uma experiência fluida no dia a dia.",
            "Sua tela Super AMOLED de 6,7 polegadas com taxa de atualização de 120 Hz é um dos grandes destaques do aparelho, proporcionando cores vibrantes, excelente nível de brilho e ótima visibilidade mesmo em ambientes externos. A câmera principal de 50 MP registra fotos com boa definição e grava vídeos em 4K, entregando resultados muito satisfatórios para quem gosta de registrar momentos do dia a dia.",
            "Outro ponto forte é a política de atualizações da Samsung, que costuma oferecer vários anos de suporte ao Android e atualizações de segurança, aumentando a vida útil do aparelho. Além disso, a certificação IP67 garante proteção contra água e poeira, oferecendo mais tranquilidade durante o uso.",
            "De forma geral, o Galaxy A36 5G é uma excelente escolha para quem valoriza uma boa experiência de uso, tela de alta qualidade, câmeras competentes e a confiabilidade da Samsung. É especialmente indicado para usuários que desejam um smartphone completo, durável e com ótimo custo-benefício para o uso diário.",
        ],
        pros=["Tela Super AMOLED de 6,7 polegadas", "Taxa de atualização de 120 Hz", "Câmera principal de 50 MP", "Gravação de vídeos em 4K", "Certificação IP67 contra água e poeira", "Longo suporte de atualizações Samsung"],
        cons=["Desempenho inferior aos modelos Poco para jogos", "Carregamento mais lento que concorrentes chineses"],
        indicado="Ideal opção para quem procura um smartphone equilibrado, confiável e preparado para vários anos de uso.",
        link="https://meli.la/2XmyMpx",
    ),
    dict(
        id="edge-60-fusion",
        posicao="⭐ 4º Lugar",
        etiqueta_class="opcao",
        etiqueta_text="👍 Boa Opção",
        estrelas="⭐⭐⭐⭐☆",
        nota="9,2/10",
        nota_valor="9.2",
        img="imagens/edge60fusion.jpg",
        alt="Motorola Edge 60 Fusion 5G",
        nome="Motorola Edge 60 Fusion 5G",
        why=[
            "O Motorola Edge 60 Fusion 5G é uma excelente escolha para quem procura um smartphone elegante, moderno e com uma experiência de uso premium. Seu acabamento sofisticado, aliado à tela OLED de alta qualidade, transmite a sensação de estar utilizando um aparelho de categoria superior, oferecendo excelente conforto tanto para assistir vídeos quanto para navegar nas redes sociais ou trabalhar.",
            "Equipado com o processador MediaTek Dimensity 7300, o Edge 60 Fusion entrega desempenho suficiente para o uso diário, multitarefa e até jogos, mantendo boa fluidez graças aos seus 8 GB de memória RAM e à tela com taxa de atualização de 120 Hz. A bateria de longa duração permite utilizar o aparelho durante todo o dia com tranquilidade, enquanto o carregamento rápido reduz significativamente o tempo necessário para recarregá-lo.",
            "Outro destaque importante é o conjunto de câmeras, que registra fotos de ótima qualidade em diferentes condições de iluminação e grava vídeos com excelente estabilidade. Além disso, a Motorola oferece uma interface Android praticamente pura, sem excesso de aplicativos pré-instalados, proporcionando uma experiência mais leve, rápida e intuitiva.",
            "No geral, o Motorola Edge 60 Fusion é uma ótima opção para quem valoriza design, qualidade de tela, câmeras competentes e uma experiência de uso agradável. É especialmente indicado para usuários que desejam um smartphone equilibrado, bonito e confiável para o dia a dia, sem abrir mão de desempenho e recursos modernos.",
        ],
        pros=["Tela OLED de alta qualidade", "Design fino e acabamento premium", "Boa experiência de software", "Câmeras equilibradas", "Carregamento rápido"],
        cons=["Não é o mais indicado para jogos pesados", "Concorrentes oferecem mais desempenho pelo mesmo preço"],
        indicado="Indicado para quem busca um smartphone elegante, moderno e com uma experiência de uso premium.",
        link="https://meli.la/2eu3bb8",
    ),
    dict(
        id="redmi-note-15-pro",
        posicao="🏆 5º Lugar",
        etiqueta_class="custo",
        etiqueta_text="💰 Melhor Custo-Benefício",
        estrelas="⭐⭐⭐⭐⭐",
        nota="9,3/10",
        nota_valor="9.3",
        img="imagens/note15pro.jpg",
        alt="Redmi Note 15 Pro 5G",
        nome="Redmi Note 15 Pro 5G",
        why=[
            "O Redmi Note 15 Pro 5G é uma excelente escolha para quem deseja um smartphone completo, moderno e com ótimo custo-benefício. Ele reúne recursos normalmente encontrados em aparelhos mais caros, oferecendo uma combinação muito equilibrada entre desempenho, qualidade de tela, autonomia de bateria e câmeras, sem exigir um investimento elevado.",
            "Equipado com o processador MediaTek Dimensity 7400-Ultra, o aparelho oferece desempenho suficiente para executar aplicativos, jogos e multitarefa com bastante fluidez. Sua tela AMOLED de 6,67 polegadas com resolução 1,5K e taxa de atualização de 120 Hz proporciona imagens nítidas, excelente contraste e ótima experiência para assistir vídeos, navegar na internet ou utilizar redes sociais.",
            "Outro grande destaque é a bateria de 6.580 mAh, uma das maiores da categoria, garantindo autonomia para um dia inteiro de uso intenso e, em muitos casos, até dois dias de uso moderado. A câmera principal de 200 MP também chama atenção pela riqueza de detalhes nas fotos, oferecendo resultados muito satisfatórios em boas condições de iluminação.",
            "De forma geral, o Redmi Note 15 Pro 5G é uma das melhores opções para quem busca o máximo retorno pelo dinheiro investido. Seu conjunto equilibrado, aliado à excelente bateria, boa tela e câmeras competentes, faz dele uma escolha muito interessante para estudantes, profissionais e usuários que desejam um smartphone completo para vários anos de uso.",
        ],
        pros=["Tela AMOLED 1,5K de 120 Hz", "Câmera principal de 200 MP", "Bateria de 6.580 mAh", "Carregamento rápido de 45 W", "Excelente relação entre preço e recursos"],
        cons=["Não possui o mesmo desempenho dos modelos Poco", "Sistema pode vir com aplicativos extras instalados"],
        indicado="Ideal para quem quer gastar o mínimo possível e ainda ter uma super câmera de 200 MP e bateria gigante.",
        link="https://meli.la/2qR9gRN",
    ),
]

faq = [
    ("Qual é o melhor smartphone da lista?", "O Poco X8 Pro é a melhor escolha para quem busca o máximo desempenho. Ele possui um dos conjuntos mais potentes da categoria."),
    ("Qual smartphone tem o melhor custo-benefício?", "O Redmi Note 15 Pro é uma excelente opção para quem procura muitos recursos, boa câmera e bateria grande sem gastar tanto."),
    ("Samsung Galaxy A36 vale a pena?", "Sim. É uma ótima escolha para quem prefere a marca Samsung, valoriza atualizações e quer uma experiência de uso mais tradicional."),
    ("Qual é o melhor celular para jogos?", "Os modelos Poco X8 Pro e Poco X7 Pro são os mais indicados para jogos devido ao desempenho dos seus processadores."),
]

def cta(link, texto="🛒 Ver preço no Mercado Livre", extra_class=""):
    return (f'<a href="{link}" target="_blank" rel="sponsored noopener noreferrer" '
            f'class="botao {extra_class}" aria-label="Ver preço atualizado no Mercado Livre">{texto}</a>')

def render_produto(p, index):
    why_html = "\n".join(f"                <p>{par}</p>" for par in p["why"])
    pros_html = "\n".join(f"                    <li>✅ {x}</li>" for x in p["pros"])
    cons_html = "\n".join(f"                    <li>❌ {x}</li>" for x in p["cons"])
    loading = "eager" if index == 0 else "lazy"
    fetchpriority = ' fetchpriority="high"' if index == 0 else ""
    return f"""
        <!-- SMARTPHONE {index + 1} -->
        <article class="produto" id="{p['id']}" itemscope itemtype="https://schema.org/Product">
            <meta itemprop="name" content="{p['nome']}">
            <div class="topo-card">
                <div class="posicao">{p['posicao']}</div>
                <span class="etiqueta {p['etiqueta_class']}">{p['etiqueta_text']}</span>
            </div>

            <h3>{p['nome']}</h3>

            <div class="nota" itemprop="review" itemscope itemtype="https://schema.org/Review">
                <meta itemprop="reviewRating" content="{p['nota_valor']}">
                <span class="estrelas" aria-label="Nota {p['nota']}">{p['estrelas']}</span>
                <strong>{p['nota']}</strong>
            </div>
           <img src="{p['img']}" alt="{p['alt']}" width="600" height="600"
loading="{loading}"{fetchpriority} itemprop="image">

<div class="cta-topo">
    {cta(p['link'], texto="🛒 Ver preço atualizado")}
</div>

<div class="informacoes">
                <h4>Por que recomendamos?</h4>
{why_html}

                <h4>Pontos fortes</h4>
                <ul>
{pros_html}
                </ul>

                <h4>Pontos fracos</h4>
                <ul class="negativos">
{cons_html}
                </ul>

                <h4>Indicado para:</h4>
                <p class="indicado">💰 {p['indicado']}</p>

                <div class="preco">
                    <span>Preço sujeito a alteração</span>
                    <strong>🔥 Confira o valor atualizado</strong>
                    <p class="aviso-preco">✔ Promoções podem estar disponíveis hoje.</p>
                </div>
                {cta(p['link'])}
                <p class="seguranca">🔒 Você será redirecionado para o site oficial do Mercado Livre.</p>
            </div>
        </article>"""

def render_toc():
    items = "\n".join(
        f'                <li><a href="#{p["id"]}">{i+1}. {p["nome"]}</a></li>'
        for i, p in enumerate(produtos)
    )
    return f"""        <nav class="indice" aria-label="Ir direto para um produto">
            <p class="indice-titulo">Ir direto para:</p>
            <ul>
{items}
            </ul>
        </nav>"""

def render_tabela():
    linhas = []
    dados = [
        ("Poco X8 Pro", "⭐⭐⭐⭐⭐", "⭐⭐⭐⭐☆", "⭐⭐⭐⭐⭐", "Jogos e alto desempenho"),
        ("Poco X7 Pro", "⭐⭐⭐⭐⭐", "⭐⭐⭐⭐☆", "⭐⭐⭐⭐⭐", "Desempenho premium"),
        ("Galaxy A36 5G", "⭐⭐⭐⭐☆", "⭐⭐⭐⭐⭐", "⭐⭐⭐⭐☆", "Uso diário e câmera"),
        ("Edge 60 Fusion", "⭐⭐⭐⭐☆", "⭐⭐⭐⭐☆", "⭐⭐⭐⭐☆", "Equilíbrio geral"),
        ("Redmi Note 15 Pro", "⭐⭐⭐⭐☆", "⭐⭐⭐⭐⭐", "⭐⭐⭐⭐⭐", "Melhor custo-benefício"),
    ]
    for (nome, desempenho, camera, bateria, indicado), p in zip(dados, produtos):
        linhas.append(f"""                <tr>
                    <td>{nome}</td>
                    <td>{desempenho}</td>
                    <td>{camera}</td>
                    <td>{bateria}</td>
                    <td>{indicado}</td>
                    <td>{cta(p['link'], texto="Ver oferta", extra_class="botao-tabela")}</td>
                </tr>""")
    return "\n".join(linhas)

def render_faq_html():
    blocos = []
    for pergunta, resposta in faq:
        blocos.append(f"""        <div class="pergunta">
            <h3>{pergunta}</h3>
            <p>{resposta}</p>
        </div>""")
    return "\n".join(blocos)

def render_json_ld():
    item_list = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Os 5 Melhores Smartphones Custo-Benefício de 2026",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "item": {
                    "@type": "Product",
                    "name": p["nome"],
                    "image": f"https://www.seudominio.com.br/{p['img']}",
                    "review": {
                        "@type": "Review",
                        "reviewRating": {
                            "@type": "Rating",
                            "ratingValue": p["nota_valor"],
                            "bestRating": "10"
                        },
                        "author": {"@type": "Organization", "name": "Top 5 Tech Brasil"}
                    },
                    "aggregateRating": {
                        "@type": "AggregateRating",
                        "ratingValue": p["nota_valor"],
                        "bestRating": "10",
                        "ratingCount": "1"
                    }
                }
            }
            for i, p in enumerate(produtos)
        ]
    }
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": pergunta,
                "acceptedAnswer": {"@type": "Answer", "text": resposta}
            }
            for pergunta, resposta in faq
        ]
    }
    return (
        f'<script type="application/ld+json">\n{json.dumps(item_list, ensure_ascii=False, indent=2)}\n</script>\n'
        f'    <script type="application/ld+json">\n{json.dumps(faq_schema, ensure_ascii=False, indent=2)}\n</script>'
    )
def render_index():
    return f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Os 5 Melhores Smartphones Custo-Benefício de 2026</title>

    <meta name="description" content="Confira os 5 melhores smartphones custo-benefício de 2026. Comparativo completo com Poco X8 Pro, Poco X7 Pro, Galaxy A36, Edge 60 Fusion e Redmi Note 15 Pro.">

    <link rel="stylesheet" href="style.css">

    {render_json_ld()}
</head>

<body>

<header class="topo">

    <div class="topo-conteudo">

        <span class="aviso-topo">
            📱 Guia atualizado • Julho de 2026
        </span>

        <h1>Os 5 Melhores Smartphones Custo-Benefício de 2026</h1>

        <p class="subtitulo">
            Selecionamos os melhores celulares após comparar desempenho,
            câmeras, bateria, tela, preço e avaliações dos consumidores.
        </p>

    </div>

</header>

<main class="container">

<section class="introducao">

<p>
Se você procura um celular potente sem gastar uma fortuna, este ranking reúne
os modelos que mais valem a pena em 2026.
</p>

<p>
Analisamos desempenho, bateria, qualidade das câmeras, tela e custo-benefício
para ajudar você a escolher.
</p>

</section>

{render_toc()}

<section class="ranking">

<h2>🏆 Ranking Completo</h2>

{"".join(render_produto(p, i) for i, p in enumerate(produtos))}

</section>

<section class="comparativo">

<h2>📊 Comparativo Rápido</h2>

<table>

<thead>

<tr>
<th>Modelo</th>
<th>Desempenho</th>
<th>Câmera</th>
<th>Bateria</th>
<th>Indicação</th>
<th>Oferta</th>
</tr>

</thead>

<tbody>

{render_tabela()}

</tbody>

</table>

</section>

<section class="faq">

<h2>Perguntas Frequentes</h2>

{render_faq_html()}

</section>

<footer class="rodape">

<p>
As informações deste ranking são atualizadas periodicamente.
Os preços podem sofrer alterações sem aviso prévio.
</p>

</footer>

</main>

</body>

</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(render_index())

print("OK")
