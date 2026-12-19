# Site da escritora Mônica Dabus

Site estático publicado pelo GitHub Pages (branch `main`).

- `index.html`, `livros/`, `sobre/`, `estudar/`, `contato/`: páginas do site
- `livros/<livro>/`: uma página para cada livro (endereço próprio para compartilhar)
- `css/site.css` e `js/site.js`: visual e comportamento, iguais em todas as páginas
- `dados/*.json`: conteúdo editado pelo painel (Pages CMS): mensagem da semana, palestras, imprensa, agenda, cartas, reflexões
- `img/`: fotos, capas, ícone e imagem de compartilhamento
- `_gerador/`: script que gera as páginas (não é publicado). Para mudar livros ou textos fixos, edite `_gerador/` e rode `python3 _gerador/gerar.py`

Atualizações são feitas pelo projeto "Site Mônica" no Claude: cada mudança enviada para a branch `main` é publicada automaticamente.
