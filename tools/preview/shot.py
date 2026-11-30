#!/usr/bin/env python3
"""Tira os prints da prévia.

Requer:  pip install playwright && playwright install chromium
(ou defina CHROME_PATH para usar um Chrome já instalado)

Gera, a partir da raiz do repositório:
  screenshots/preview-full.png   escuro + claro, alta resolução (para o README)
  screenshot.png                 512x288, modo escuro (para a loja)
  screenshots/icons-lucide.png   árvore no escuro com os ícones Lucide (README)
  screenshots/icons-lazyvim.png  a mesma árvore com os ícones LazyVim (README)
"""
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
os.makedirs(os.path.join(ROOT, "screenshots"), exist_ok=True)

with sync_playwright() as p:
    kw = {"executable_path": os.environ["CHROME_PATH"]} if os.environ.get("CHROME_PATH") else {}
    b = p.chromium.launch(**kw)

    pg = b.new_page(viewport={"width": 1180, "height": 1322}, device_scale_factor=2)
    pg.goto("file://" + os.path.join(HERE, "preview.html")); pg.wait_for_timeout(400)
    pg.screenshot(path=os.path.join(ROOT, "screenshots", "preview-full.png"), full_page=True)

    pg = b.new_page(viewport={"width": 1024, "height": 576}, device_scale_factor=0.5)
    pg.goto("file://" + os.path.join(HERE, "store.html")); pg.wait_for_timeout(400)
    pg.screenshot(path=os.path.join(ROOT, "screenshot.png"))

    pg = b.new_page(viewport={"width": 1180, "height": 660}, device_scale_factor=2)
    pg.goto("file://" + os.path.join(HERE, "preview.html")); pg.wait_for_timeout(400)
    for style in ("lucide", "lazyvim"):
        pg.evaluate("c => document.body.classList.add(c)", f"voidink-icons-{style}")
        pg.screenshot(path=os.path.join(ROOT, "screenshots", f"icons-{style}.png"),
                      clip={"x": 0, "y": 0, "width": 278, "height": 660})
        pg.evaluate("c => document.body.classList.remove(c)", f"voidink-icons-{style}")

    b.close()
print("ok: screenshots/preview-full.png, screenshot.png e screenshots/icons-*.png")
