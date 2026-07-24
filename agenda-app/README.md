# Agenda dela

Web app simples e PWA para agenda de compromissos.

## O que está incluso

- `index.html`: interface principal com criação e listagem de compromissos
- `manifest.json`: configura o app para instalação como PWA
- `service-worker.js`: cache offline básico
- `icon.svg`: ícone do app

## Como testar

1. Abra um terminal em `agenda-app`
2. Execute `py -m http.server 8000`
3. Acesse `http://localhost:8000`
4. No navegador, use o prompt de instalação ou `Adicionar à Tela Inicial`

## Recursos

- Salva tarefas em `localStorage`
- Filtra por todos, hoje e favoritos
- Marca/desmarca favoritos
- Limpa todos os compromissos
- Funciona offline após o primeiro carregamento
