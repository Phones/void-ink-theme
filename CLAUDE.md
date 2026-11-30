# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## REGRA OBRIGATÓRIA: git
**Nunca faça commit, push, merge, tag ou release sem que o usuário mande explicitamente naquela mensagem.** Se ele não falar, não faça, de jeito nenhum: nem "para adiantar", nem porque terminou uma tarefa, nem porque um commit anterior foi autorizado. Cada autorização vale só para aquela ação. Na dúvida, pergunte.
- Branches em **inglês**, com prefixo de tipo: `feat/`, `fix/`, `hotfix/`, `docs/`… (ex.: `feat/neutral-palette`). As mensagens de commit ficam em português.

## Sandbox
O Claude roda dentro do sandbox ai-jail e **não enxerga os vaults do usuário** (ex.: `~/Documentos`). Nada fora do repositório deve ser presumido a partir do que aparece no sandbox:
- Pergunte qual vault, caminho ou app usar; a escolha é sempre do usuário.
- Comandos que ele vai rodar no próprio terminal devem ter caminhos absolutos exatos. Nunca use placeholders como `<VAULT>`, porque ele pode colar o comando como está.
- Para testar no Obsidian real, gere os arquivos dentro do repo (ex.: a pasta `Teste Void Ink/`, ignorada pelo git, com arquivos de vários tipos) e passe o comando exato para ele mover a pasta para o vault.

## O que é
**Void Ink**: um tema CSS para Obsidian (escuro + claro), publicado na loja da comunidade. Não tem build, nem dependências, nem testes. O produto é só `theme.css` + `manifest.json`. O usuário é brasileiro: comentários do CSS e README ficam em **português**.

**Conceito:** "o vazio": fundo quase preto com toque violeta e um brilho violeta no "horizonte de eventos". É elegante, calmo e escuro, com cor só onde ajuda (ícones, etiquetas, destaques). A prioridade nº 1 é a **árvore de arquivos**: ícone de pasta aberta/fechada, ícone e cor por tipo de arquivo, e etiqueta com a extensão (inclusive `md`). O `theme.css` é a fonte da verdade da paleta, dos tipos e das pastas especiais.

**Ideias para versões futuras (fora da v1):**
- ícones nas abas (`.workspace-tab-header[data-type]`) e no título da nota;
- variantes de cor de destaque (ciano, rosa) via Style Settings.

## DOM do Obsidian (1.6+) que o tema usa
- **Pasta:** `.nav-folder` > `.nav-folder-title[data-path]` > `.nav-folder-title-content`. Aberta = `.nav-folder:not(.is-collapsed) > .nav-folder-title`.
- **Arquivo:** `.nav-file-title[data-path]` (ativo: `.is-active`) > `.nav-file-title-content` + `.nav-file-tag`.
  - O `data-path` é o caminho completo relativo ao vault, com extensão.
  - A `.nav-file-tag` só existe para arquivos não-md.
  - Ao renomear, o conteúdo ganha `.is-being-renamed`.
- **Aba vazia:** `.empty-state-container`. **Títulos:** `.markdown-rendered hN` (leitura), `.HyperMD-header-N` (edição), `.inline-title` (título da nota).
- Arquivos não-md só aparecem na árvore com **Configurações → Arquivos e links → Detectar todas as extensões de arquivo** ligado.
- O DOM muda entre versões. Na dúvida, peça ao usuário para inspecionar com o DevTools (Ctrl+Shift+I).

## Comandos
```bash
# prévia HTML que imita o DOM do Obsidian (explorador + nota + aba vazia)
python3 tools/preview/gen.py theme.css          # → tools/preview/preview.html e store.html (ignorados pelo git)

# screenshots: screenshots/preview-full.png (README) e screenshot.png 512×288 (loja)
# playwright não está instalado no sistema: use um venv e o Chrome do sistema
python3 -m venv <scratch>/venv && <scratch>/venv/bin/pip install playwright
CHROME_PATH=/usr/bin/google-chrome <scratch>/venv/bin/python tools/preview/shot.py
```
Para testar uma opção do Style Settings na prévia, adicione a classe ao `<body>` (ex.: `voidink-mono-icons`) ou defina `--voidink-icon-size` via playwright `page.evaluate`. Na prévia, `theme-dark`/`theme-light` ficam num `<div class="app">`, e não no `<body>` como no Obsidian. Por isso o `voidink-violet` precisa ir **nos dois** (`<body>` e `.app`), senão a paleta violeta (`.theme-dark.voidink-violet`) não aplica e a prévia mostra uma mistura dos modos.
A prévia é uma imitação (`tools/preview/mock.css` simula o layout do Obsidian). O teste final é sempre no Obsidian real:
1. Coloque `theme.css` e `manifest.json` em `.obsidian/themes/Void Ink/` do vault de teste. O nome da pasta precisa ser igual ao `name` do manifest; um symlink para o repo também funciona.
2. Escolha o tema em Configurações → Aparência → Temas.
3. Recarregue com "Reload app without saving".

**Publicação:** feita pelo diretório community.obsidian.md, que lê o `manifest.json` da branch padrão e baixa os arquivos do release. O screenshot da loja é `screenshot.png`, e os modos suportados são Dark e Light. Antes de publicar, confira as regras atuais em https://docs.obsidian.md/themes/app-themes/submit-theme.

**Release:** suba `version` em `manifest.json` e acrescente a entrada em `versions.json` (`versão do tema → minAppVersion`). Depois `git tag X.Y.Z && git push origin X.Y.Z`, com a tag **sem `v`**. `.github/workflows/release.yml` confere se a tag bate com o manifest e cria um release **rascunho** com `theme.css` e `manifest.json`. Tag e release só quando o usuário mandar (veja a regra de git no topo).

## Arquitetura do `theme.css`
Ordem: cabeçalho → bloco `/* @settings */` (Style Settings, `id: void-ink`) → 1. ícones → 2. paleta escura → 3. paleta clara → 4. árvore de arquivos → 5. atmosfera.

**Sistema de ícones (o núcleo do tema):**
- Cada ícone é um SVG Lucide (traço 2, viewBox 24) embutido como `data:` URI numa variável `--voidink-i-<nome>` no `body`.
- As cores por tipo ficam em `--voidink-c-<nome>`, definidas separadamente em `.theme-dark` e `.theme-light`.
- O ícone é desenhado no `::before` de `.nav-file-title-content` / `.nav-folder-title-content`, com `background-color: var(--voidink-icon-color)` e `mask: var(--voidink-icon)`. Ele fica no `*-title-content`, e não no `*-title`, porque o chevron ocupa a área de recuo.
- As regras por tipo **só trocam duas variáveis** (`--voidink-icon` e `--voidink-icon-color`) no `.nav-file-title` / `.nav-folder-title`. Etiqueta, gradiente do item ativo e drop-shadow herdam dessas variáveis. Para adicionar um tipo, basta criar uma regra que define essas duas variáveis.
- Os tipos são detectados por `[data-path$=".ext" i]`. Uma extensão fora das listas fica com o ícone genérico (`file`), mas ainda ganha a etiqueta. As pastas especiais usam `[data-path="Nome" i], [data-path$="/Nome" i]`; nunca use `$="Nome"` sozinho, porque pegaria "MeusNome".
- As regras de tipo têm a mesma especificidade (`:is()` herda a do argumento), então **a ordem importa**: `.excalidraw.md` vem depois de `.md` para vencer.

**Estilo de ícones LazyVim (opção `voidink-icons-lazyvim`):**
- Usa os mesmos glifos que o LazyVim mostra (mini.icons; pastas como o snacks explorer). As cores continuam as da paleta Frio, por escolha do usuário.
- O bloco `body.voidink-icons-lazyvim` redefine as variáveis `--voidink-i-*` e, nas extensões com glifo próprio (logo da linguagem, png, jpg…), define `--voidink-icon` direto.
- O bloco é **gerado** por `tools/lazyvim/gen.py` a partir da fonte Symbols Nerd Font; não edite à mão. Para mudar um glifo, edite o mapa no script, gere de novo e substitua o bloco no `theme.css`.
- A pasta Arquivo/Archive usa `--voidink-i-folder-archive` (no Lucide é o mesmo ícone do compactado).

**Etiquetas:**
- Os arquivos não-md usam a `.nav-file-tag` nativa do Obsidian, restilizada.
- As notas `.md` não têm etiqueta nativa. Ela é criada no `.nav-file-title[data-path$=".md" i]::after` com `content: var(--voidink-md-badge)` (o Excalidraw troca esse conteúdo para `"draw"`).

**Neutro × Modo violeta:**
- O padrão é neutro: fundo quase preto e notas em cinza, com o violeta nos destaques. O usuário achou o visual original "roxo demais".
- Só o **ícone** das pastas é lilás; o nome fica na cor normal do texto (o usuário testou o nome em lilás e preferiu sem).
- As cores por tipo usam só **cores frias** (paleta "Frio"), porque o usuário achou que verde, laranja, amarelo e vermelho vivos não combinavam com o tema. Não reintroduza cores quentes.
- O visual original existe como opção `voidink-violet`. Os blocos `.theme-dark.voidink-violet` e `.theme-light.voidink-violet` sobrescrevem só as variáveis que mudam.
- O destaque do item ativo usa `--voidink-active-color`, definido no `.nav-file-title`: é a cor de destaque no neutro e a cor do tipo no modo violeta.
- O brilho dos títulos vem de `--voidink-h1-glow` e `--voidink-h2-glow`.
- Toda cor nova de fundo, texto, nota ou pasta precisa de valor nas quatro combinações (escuro/claro × neutro/violeta).

**Style Settings:**
- Os `class-toggle` viram classes no `<body>`, e as regras ficam no fim de cada seção como `body.voidink-<opção> …`. A especificidade maior de `body.` garante que vençam as regras de tipo.
- O slider define `--voidink-icon-size`.

## Regras do projeto
- O prefixo `voidink-` vale para **tudo**: variáveis, classes, ids do `@settings` e keyframes.
- Nada remoto: sem `@import url()`, sem fontes da web e sem imagens externas. Só `data:` URIs.
- Prefira variáveis do Obsidian a seletores profundos. Evite `!important` (só `.is-being-renamed` usa).
- Respeite a cor de destaque do usuário: use `--accent-h/s/l` e `--interactive-accent`, nunca um violeta fixo para elementos de destaque.
- Mantenha os modos escuro e claro: toda cor nova precisa de valor nas duas paletas.
- Animações precisam respeitar `prefers-reduced-motion`.
- Ao mudar o visual, regenere `screenshot.png` e `screenshots/preview-full.png`.
- A licença é **GPL-3.0** (escolha do usuário, diferente do MIT sugerido no kit). Ícones no estilo Lucide (ISC), com crédito no README.
