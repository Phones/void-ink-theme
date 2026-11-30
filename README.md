# Void Ink

> Um tema para Obsidian inspirado no vazio: fundo quase preto com um toque de violeta, um brilho no horizonte de eventos, ícones por tipo de arquivo e etiquetas de extensão na árvore.

![Prévia do Void Ink (escuro em cima, claro embaixo)](screenshots/preview-full.png)

## Recursos
- **Ícones de pasta** que mudam entre fechada e aberta
- **Pastas especiais** com ícone próprio (pelo nome, em qualquer nível):
  `Inbox`/`Entrada`, `Templates`/`Modelos`, `Attachments`/`Assets`/`Anexos`,
  `Daily`/`Journal`/`Diário`, `Archive`/`Arquivo`, `Void`/`Void Ink`
- **Ícone e cor por tipo de arquivo**: notas, Excalidraw, Canvas, Bases, PDF, imagens, áudio, vídeo, código, dados (JSON/YAML), planilhas, documentos e arquivos compactados
- **Etiqueta com a extensão** ao lado do nome, inclusive `md` nas notas (e `draw` no Excalidraw)
- Visual **neutro** por padrão: fundo quase preto, notas em cinza, pastas em lilás e tipos de arquivo em **cores frias** (azul, ciano, verde-água, índigo, magenta) que combinam com o violeta. Quem preferir tudo violeta pode ligar o **Modo violeta**
- Títulos com brilho suave, linha horizontal que some nas pontas e um pequeno **buraco negro** na aba vazia
- Modo **escuro** e **claro**
- Respeita a cor de destaque escolhida em Configurações → Aparência
- Dois estilos de ícone: **Lucide** (traço fino, o padrão) ou **LazyVim** (os mesmos ícones do mini.icons, com o logo de cada linguagem)
- Opções via [Style Settings](https://github.com/mgmeyers/obsidian-style-settings)

## Instalação
**Pela loja:** Configurações → Aparência → Temas → Gerenciar → procure "Void Ink".

**Manual:** baixe `theme.css` e `manifest.json` do [último release](https://github.com/Phones/void-ink-theme/releases/latest) e coloque em
`.obsidian/themes/Void Ink/` dentro do seu vault. Depois escolha o tema em Configurações → Aparência → Temas.

> **Importante:** para ver PDFs, imagens, zips etc. na árvore, ative
> **Configurações → Arquivos e links → Detectar todas as extensões de arquivo**.

## Opções (Style Settings)
| Opção | O que faz |
|---|---|
| Estilo dos ícones | Lucide (padrão) ou LazyVim (ícones do mini.icons/Nerd Fonts). As cores continuam as do tema |
| Esconder etiquetas de extensão | Remove todas as etiquetas (`md`, `pdf`, `png`...) |
| Esconder etiqueta "md" das notas | Mantém as etiquetas só nos arquivos que não são notas |
| Ícones monocromáticos | Ícones e etiquetas na mesma cor neutra |
| Esconder ícones | Remove os ícones da árvore |
| Tamanho dos ícones | De 12 a 20 px |
| Modo violeta | Fundo com toque violeta e notas e títulos em violeta (o visual original) |
| Desligar brilhos | Tira o glow dos títulos e do item ativo, e o buraco negro da aba vazia |

## Personalizar com um snippet
Crie um arquivo em `.obsidian/snippets/` e ative em Configurações → Aparência → Snippets de CSS.

**Um tipo de arquivo novo:**
```css
.nav-file-title[data-path$=".kra" i] {
  --voidink-icon: var(--voidink-i-image);
  --voidink-icon-color: #f0abfc;
}
```

**Uma pasta especial nova** (o nome exato, em qualquer nível):
```css
.nav-files-container .nav-folder-title:is([data-path="Livros" i], [data-path$="/Livros" i]) {
  --voidink-icon: var(--voidink-i-pdf);
  --voidink-icon-color: var(--voidink-c-pdf);
}
```

Ícones disponíveis: `folder`, `folder-open`, `file`, `note`, `draw`, `canvas`, `base`, `pdf`, `image`, `audio`, `video`, `code`, `data`, `table`, `doc`, `archive`, `templates`, `attach`, `daily`, `inbox`, `star` (use como `var(--voidink-i-NOME)`).
Cores: `folder`, `folder-open`, `file`, `note`, `draw`, `canvas`, `base`, `pdf`, `image`, `audio`, `video`, `code`, `data`, `table`, `doc`, `archive`, `special` (use como `var(--voidink-c-NOME)`).

## Desenvolvimento
A prévia em `tools/preview/` imita o DOM do Obsidian para iterar rápido:
```bash
python3 tools/preview/gen.py theme.css   # gera tools/preview/preview.html
python3 tools/preview/shot.py            # gera screenshots/preview-full.png e screenshot.png (requer playwright)
```
O estilo de ícones LazyVim é gerado por `tools/lazyvim/gen.py`, a partir da fonte Symbols Nerd Font (veja as instruções no próprio script).
Para publicar uma versão: atualize `version` em `manifest.json` e `versions.json`, depois
`git tag 1.0.0 && git push origin 1.0.0`. O workflow cria um release rascunho com `theme.css` e `manifest.json`.

## Créditos
- Ícones no estilo [Lucide](https://lucide.dev) (licença ISC).
- Estilo LazyVim: glifos de [Nerd Fonts](https://www.nerdfonts.com) (MIT), na mesma escolha do [mini.icons](https://github.com/nvim-mini/mini.icons) usado pelo [LazyVim](https://www.lazyvim.org). A maioria vem do [Material Design Icons](https://pictogrammers.com/library/mdi/) (Apache-2.0); CSV, YAML, shell e JSX vêm do [Seti UI](https://github.com/jesseweed/seti-ui) (MIT) e TSX do [Devicons](https://github.com/vorillaz/devicons) (MIT).

## Licença
[GPL-3.0](LICENSE)
