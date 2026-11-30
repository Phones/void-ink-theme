"""Gera o bloco CSS do estilo de ícones "LazyVim" do Void Ink.

Os desenhos são os glifos Nerd Font que o mini.icons (usado pelo LazyVim)
mostra para cada tipo de arquivo. O script lê os contornos direto da fonte
"Symbols Nerd Font" e imprime o CSS com os SVGs embutidos.

Uso:
  pip install fonttools
  # baixe NerdFontsSymbolsOnly.zip (github.com/ryanoasis/nerd-fonts/releases)
  # e glyphnames.json (raw do repositório nerd-fonts)
  python3 tools/lazyvim/gen.py SymbolsNerdFont-Regular.ttf glyphnames.json > bloco.css
Depois cole o bloco no lugar do atual em theme.css (seção "Estilo LazyVim").
"""
import json
import sys

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

# variáveis de categoria do tema → glifo (pastas e tipos genéricos)
CATEGORY = {
    "folder": "md-folder",                 # snacks explorer: dir
    "folder-open": "md-folder_open",       # snacks explorer: dir_open
    "file": "md-file",                     # mini.icons: padrão
    "note": "md-language_markdown",
    "draw": "md-draw",
    "canvas": "md-view_dashboard",
    "base": "md-table_large",
    "pdf": "md-file_pdf_box",
    "image": "md-file_image",
    "audio": "md-file_music",
    "video": "md-file_video",
    "code": "md-file_code",
    "data": "md-code_json",
    "table": "md-file_table",
    "doc": "md-file_document",
    "archive": "md-zip_box",
    # pastas especiais (glifos de pasta, como o mini.icons faz)
    "templates": "md-folder_table",        # mini.icons: Templates
    "attach": "md-folder_image",           # mini.icons: Pictures
    "daily": "md-folder_clock",
    "inbox": "md-folder_download",         # mini.icons: Downloads
    "folder-archive": "md-folder_zip",
    "star": "md-folder_star",
}

# extensões com glifo próprio no mini.icons (diferente do da categoria)
EXTENSIONS = {
    "md-file_png_box": ["png"],
    "md-file_jpg_box": ["jpg", "jpeg"],
    "md-file_gif_box": ["gif"],
    "md-svg": ["svg"],
    "md-microsoft_word": ["doc", "docx"],
    "md-microsoft_powerpoint": ["pptx"],
    "md-microsoft_excel": ["xls", "xlsx"],
    "md-format_color_text": ["rtf"],
    "md-text_long": ["txt"],
    "md-book_open_variant": ["epub"],
    "seti-csv": ["csv", "tsv"],
    "seti-yml": ["yaml", "yml"],
    "custom-toml": ["toml"],
    "md-xml": ["xml"],
    "md-language_javascript": ["js"],
    "md-language_typescript": ["ts"],
    "seti-react": ["jsx"],
    "dev-react": ["tsx"],
    "md-language_python": ["py"],
    "md-language_css3": ["css"],
    "md-language_html5": ["html"],
    "seti-shell": ["sh"],
    "md-language_lua": ["lua"],
    "md-language_rust": ["rs"],
    "md-language_go": ["go"],
    "md-language_java": ["java"],
    "md-language_c": ["c"],
    "md-language_cpp": ["cpp"],
    "md-language_ruby": ["rb"],
    "md-language_php": ["php"],
    "md-database": ["sql"],
}

PAD = 0.09  # respiro em volta do glifo, parecido com o dos ícones Lucide


def svg_for(font, glyphs, cmap, names, name):
    cp = int(names[name]["code"], 16)
    gname = cmap[cp]
    b = BoundsPen(glyphs)
    glyphs[gname].draw(b)
    x0, y0, x1, y1 = b.bounds
    side = max(x1 - x0, y1 - y0) * (1 + 2 * PAD)
    k = 24 / side  # leva o glifo para uma caixa 24x24, como os ícones Lucide
    left = (x0 + x1) / 2 - side / 2
    top = (y0 + y1) / 2 + side / 2
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    glyphs[gname].draw(TransformPen(pen, (k, 0, 0, -k, -left * k, top * k)))
    return (f"url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' "
            f"viewBox='0 0 24 24'><path d='{pen.getCommands()}'/></svg>\")")


def main(font_path, names_path):
    font = TTFont(font_path)
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    names = json.load(open(names_path, encoding="utf8"))
    out = ["body.voidink-icons-lazyvim {"]
    for var, name in CATEGORY.items():
        out.append(f"  --voidink-i-{var}: {svg_for(font, glyphs, cmap, names, name)};")
    out.append("}")
    for name, exts in EXTENSIONS.items():
        sel = ", ".join(f'[data-path$=".{e}" i]' for e in exts)
        out.append(f"body.voidink-icons-lazyvim .nav-file-title:is({sel}) {{")
        out.append(f"  --voidink-icon: {svg_for(font, glyphs, cmap, names, name)};")
        out.append("}")
    print("\n".join(out))


if __name__ == "__main__":
    main(*sys.argv[1:3])
