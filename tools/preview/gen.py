#!/usr/bin/env python3
"""Gera uma prévia HTML que imita o DOM do Obsidian (explorador + nota + aba vazia).

Uso:  python3 tools/preview/gen.py [caminho/do/theme.css]
Saída: tools/preview/preview.html (escuro + claro) e tools/preview/store.html (só escuro, 1024x576)

É só uma imitação para iterar rápido. Teste sempre no Obsidian real também.
"""
import os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
css_path = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "theme.css"))
if not os.path.exists(css_path):
    sys.exit(f"theme.css não encontrado: {css_path}")
css_rel = os.path.relpath(css_path, HERE).replace(os.sep, "/")

# (tipo, caminho, recolhida?/ativo?, filhos)
TREE = [
    ("folder", "Inbox", False, [("file", "Ideia solta.md")]),
    ("folder", "Projetos", False, [
        ("folder", "Projetos/Site", False, [
            ("file", "Projetos/Site/index.html"), ("file", "Projetos/Site/style.css"),
            ("file", "Projetos/Site/app.ts"), ("file", "Projetos/Site/config.json")]),
        ("file", "Projetos/Roadmap.canvas"), ("file", "Projetos/Tarefas.base"),
        ("file", "Projetos/Orçamento.csv"), ("file", "Projetos/Arquitetura.excalidraw.md"),
        ("file", "Projetos/Plano.md", True)]),
    ("folder", "Daily", True, []),
    ("folder", "Attachments", False, [
        ("file", "Attachments/capa.png"), ("file", "Attachments/artigo.pdf"),
        ("file", "Attachments/podcast.mp3"), ("file", "Attachments/demo.mp4"),
        ("file", "Attachments/backup.zip"), ("file", "Attachments/contrato.docx")]),
    ("folder", "Templates", True, []),
    ("folder", "Archive", True, []),
    ("folder", "Leituras", True, []),
    ("file", "Bem-vindo.md"),
]

def ext(p):
    n = p.split("/")[-1]
    return None if n.endswith(".md") else n.rsplit(".", 1)[1]

def name(p):
    n = p.split("/")[-1]
    return n[:-3] if n.endswith(".md") else n.rsplit(".", 1)[0]

def render(items, depth=0):
    out = ""
    for it in items:
        pad = 24 + depth * 17
        if it[0] == "folder":
            _, p, coll, ch = it
            out += (f'<div class="tree-item nav-folder{" is-collapsed" if coll else ""}">'
                    f'<div class="tree-item-self nav-folder-title" data-path="{html.escape(p)}" style="padding-left:{pad}px">'
                    f'<span class="chev">{"›" if coll else "⌄"}</span>'
                    f'<div class="tree-item-inner nav-folder-title-content">{html.escape(p.split("/")[-1])}</div></div>')
            if not coll:
                out += '<div class="tree-item-children nav-folder-children">' + render(ch, depth + 1) + "</div>"
            out += "</div>"
        else:
            p = it[1]; active = len(it) > 2
            e = ext(p)
            tag = f'<div class="nav-file-tag">{e.upper()}</div>' if e else ""
            out += (f'<div class="tree-item nav-file"><div class="tree-item-self nav-file-title{" is-active" if active else ""}" '
                    f'data-path="{html.escape(p)}" style="padding-left:{pad}px">'
                    f'<div class="tree-item-inner nav-file-title-content">{html.escape(name(p))}</div>{tag}</div></div>')
    return out

TREE_HTML = render(TREE)

def app(cls, height):
    return f'''<div class="app {cls}" style="height:{height}px">
 <div class="side"><div class="vault">◉ Meu Vault</div><div class="nav-files-container">{TREE_HTML}</div></div>
 <div class="main">
  <div class="tabs"><div class="workspace-tab-header is-active">Plano</div><div class="workspace-tab-header">Nova aba</div></div>
  <div class="markdown-rendered">
   <h1>Plano do projeto</h1>
   <p>Tudo começa no <strong>vazio</strong>. Links como <a class="internal-link">Roadmap</a> e tags <span class="tag">#void</span> herdam o violeta.</p>
   <h2>Objetivos</h2>
   <ul><li>Organizar as pastas</li><li>Ver o tipo de cada arquivo na árvore</li></ul>
   <blockquote>“O vazio não é ausência — é espaço para começar.”</blockquote>
   <hr>
   <h3>Notas</h3><p>Código inline: <code>theme.css</code></p>
  </div>
  <div class="empty"><div class="empty-state-container"><div class="t">Nenhum arquivo aberto</div><div class="a">Criar nova nota</div></div></div>
 </div></div>'''

def page(body):
    return (f'<!doctype html><html><head><meta charset="utf-8">'
            f'<link rel="stylesheet" href="mock.css"><link rel="stylesheet" href="{css_rel}">'
            f'</head><body>{body}</body></html>')

open(os.path.join(HERE, "preview.html"), "w", encoding="utf-8").write(
    page(app("theme-dark", 660) + app("theme-light", 660)))
open(os.path.join(HERE, "store.html"), "w", encoding="utf-8").write(
    page(app("theme-dark store", 576)))
print("ok: preview.html e store.html gerados com", css_rel)
