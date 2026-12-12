# Mídia de terceiros (copiada de outros sites)

Política decidida pelo dono do site em 29/11/2026: imagens achadas na internet podem ser hospedadas aqui, sempre com
crédito e link para a origem embaixo de cada uma, e saem do ar assim que alguém pedir (contato@vassoura.com.br).

- Um manifesto JSON por página (`<pagina>.json`): para cada imagem, o arquivo servido, a página de origem, o arquivo
  original, o autor, a licença declarada na origem e a data da cópia.
- Arquivos: `src-site/static/img/<pagina>/<key>.webp` (até 1200 px) e `<key>-640.webp`.

## Tirar uma imagem (pedido de remoção)

1. Apague a entrada dela no manifesto.
2. Apague `<key>.webp` e `<key>-640.webp`.
3. Rode `python3 site-v2/src-site/build.py`, faça commit (com o `dates.json`) e push em `main`.

A página pula qualquer imagem que não esteja no manifesto, então o passo 1 sozinho já tira a foto da página.
Vídeos não ficam aqui: são embeds do YouTube (youtube-nocookie) que só carregam depois do toque.
