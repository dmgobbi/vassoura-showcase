"""Text patches applied to the original (Astro) pages imported from ORIG."""
import re
from vsite.content import FAQ3
GLOBAL_PATCH = [
 (r'Guias, testes com método público e as vassouras do mundo\. Independente de qualquer marca\.', 'Guias, catálogo de vassouras, método de teste aberto e as vassouras do mundo. Independente de qualquer marca.'),
 (r' Por enquanto, não vendemos vassouras\.', ''),
]
PATCH = {
 'guias/vassoura-emborrachada.html': [(r'<h2 id="mais-vendidas">.*?(?=<h2)', '<h2 id="formatos">Os formatos mais comuns</h2><p>Nas lojas, a vassoura emborrachada aparece em três formatos: só cerdas de borracha; cerdas com um <strong>rodo na lateral</strong>, o chamado “2 em 1”; e rodos de silicone vendidos como “vassoura mágica”. Para pelo de pet e tapete, prefira cerdas mais longas e flexíveis. Para puxar água, o modelo com rodo resolve as duas tarefas. Veja <a href="/guias/vassoura-magica">vassoura mágica</a> e o <a href="/catalogo/vassoura-emborrachada">catálogo</a>.</p>'),
     (r'As mais vendidas e como usar\.', 'Os formatos e como usar.'), (r'<li><a href="#mais-vendidas">[^<]*</a></li>', '<li><a href="#formatos">Os formatos mais comuns</a></li>')],
 'guias/cabo-de-vassoura.html': [(r'Noviça, Limpamania, Condor e a piaçava nº 4, entre as <a href="[^"]*">mais vendidas</a>, são vendidas só com a base, e “vem sem cabo” é a reclamação que mais aparece nas avaliações\.', 'Muitas vassouras, principalmente nas lojas online, são vendidas só com a base, e “vem sem cabo” é uma das reclamações mais comuns de quem compra.')],
 'perguntas.html': [
   (r'Sem cabo, de R\$ 12 a R\$ 28 nas lojas online em novembro de 2026; com cabo, de piaçava ou vassourão, até R\$ 55\.', 'Depende do material, do tamanho e de vir ou não com cabo. O preço médio de fábrica, segundo o IBGE, foi de cerca de R$ 4,25 em 2024; na loja, frete, impostos e margens elevam o valor.'),
   (r'Em 23/11/2026, de R\$ 22,49 \(piaçava nº 4, sem cabo\) a R\$ 53,97 \(Rossi\)\.', 'Costuma custar mais que a de nylon simples, porque a fibra natural é tirada e preparada à mão. Compare sempre com cabo.'),
   (r'Vassourões de 40 a 60 cm com cabo custavam de R\$ 45,90 a R\$ 53,10 no Mercado Livre em 23/11/2026\.', 'É uma das vassouras mais caras, pela base larga, pela quantidade de fibra e pelo cabo reforçado.'),
   (r'<p class="small">Perguntas coletadas em 23/11/2026[^<]*</p>', '<p class="small">Perguntas reunidas das buscas, das dúvidas de compradores e das conversas de casa.</p>'),
 ],
 'como-a-vassoura-e-feita.html': [
   (r'dessas de R\$ 25 do mercado', 'dessas do mercado'),
   (r'Preços anunciados por fornecedores, em dólar.*?(?=<p>No Brasil, o IBGE)', ''),
   (r' No cadastro de CNPJ, a atividade soma 10\.139 estabelecimentos[^)]*\)\.', ' No cadastro de CNPJ, a mesma atividade reúne milhares de estabelecimentos, contando escovas, pincéis e vassouras juntos.'),
   (r' Lista em construção, sem ordem de tamanho\.', ' A lista não segue ordem de tamanho.'),
   (r'<h2 id="pesquisando">.*?(?=</article>)', ''),
 ],
 'para-marcas.html': [(r'Formatos previstos', 'Formatos'), (r'<h2 id="contato">.*?(?=</article>)', '')],
 'guias.html': [],
}


def qa_rep(q, a):
    return (r'<dt>' + re.escape(q) + r'</dt><dd>.*?</dd>', '<dt>' + q + '</dt><dd>' + a + '</dd>')
PATCH['perguntas.html'] += [
  qa_rep('Quais são as vassouras mais vendidas?', 'Não existe ranking público de vendas por tipo. Em 2024, a indústria produziu 59,1 milhões de vassouras (IBGE); nas lojas, os tipos mais vistos são a de nylon, a de pelo, a de piaçava e a emborrachada. <a href="/vassouras-mais-populares">Saiba mais</a>'),
  qa_rep('Quanto custa uma vassoura mágica?', 'Depende de qual produto é: rodo de silicone, vassoura emborrachada, mop spray ou varredora manual têm faixas de preço bem diferentes. <a href="/guias/vassoura-magica">Saiba mais</a>'),
  qa_rep('A vassoura vem com cabo?', 'Nem sempre. Muitas vassouras, principalmente online, são vendidas só com a base. Confira o anúncio e se a rosca é universal. <a href="/guias/cabo-de-vassoura">Saiba mais</a>'),
  (r'56 perguntas que os brasileiros fazem ao Google e às lojas, com resposta curta\.', '56 perguntas sobre vassoura, com resposta curta.'),
]
_N3 = sum(len(q) for _, _, q in FAQ3)
_SEC3 = ''.join(f'<section aria-labelledby="{i}"><h2 id="{i}">{t}</h2><dl class="qa">' + ''.join(f'<dt>{q}</dt><dd>{a}</dd>' for q, a in qs) + '</dl></section>' for i, t, qs in FAQ3)
PATCH['perguntas.html'] += [
  (r'/guias/como-varrer-a-casa#ordem', '/guias/como-varrer-a-casa#cima-para-baixo'),
  (r'<p class="small">Perguntas reunidas', _SEC3.replace('\\', '\\\\') + '<p class="small">Perguntas reunidas'),
  (r'<a href="#cultura">Crenças e curiosidades</a></nav>', '<a href="#cultura">Crenças e curiosidades</a>' + ''.join(f'<a href="#{i}">{t}</a>' for i, t, _ in FAQ3) + '</nav>'),
  (r'56 perguntas sobre vassoura, com resposta curta\.', f'{56 + _N3} perguntas sobre vassoura, com resposta curta: da casa ao mundo, da história ao cinema.'),
]
PATCH['guias/cabo-de-vassoura.html'].append((r'<p>“Cabo de vassoura” é a pesquisa relacionada número 1.*?</p>', '<p>O cabo é uma das dúvidas mais comuns de quem compra vassoura, e faz sentido: muitas vassouras são vendidas só com a base, e o cabo é comprado à parte.</p>'))
PATCH['guias/vassoura-que-nao-levanta-poeira.html'] = [(r'Comparação editorial baseada no tipo de cerda, não em teste de laboratório\.', 'Comparação editorial baseada no tipo de cerda.')]

PATCH.setdefault('glossario.html',[]).append((r' É um dos tipos que mais crescem nas buscas e liderava a busca por vassoura na Amazon em novembro de 2026\. <a href="[^"]*mais-vendidas[^"]*">Mais vendidas</a>', ' <a href="/guias/vassoura-emborrachada">Guia da vassoura emborrachada</a>'))
PATCH.setdefault('guias/vassoura-emborrachada.html',[]).append((r' É um dos tipos que mais crescem nas buscas e era a vassoura mais popular na busca da Amazon em novembro de 2026\.', ''))
PATCH.setdefault('guias/vassoura-para-pelo-de-pet.html',[]).append((r'<p>Na página das <a href="[^"]*">mais vendidas</a>, compradores da vassourinha de mão Condor E-103.*?</p>', '<p>Para sofá, cama do pet e cantos de escada, uma vassourinha de mão com pá resolve sem tirar a vassoura grande do armário.</p>'))
