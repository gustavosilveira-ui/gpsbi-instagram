"""Converte as artes PNG para JPEG, o formato que a API do Instagram aceita para publicar.

Uso:  python tools/jpg.py posts/2026-12
Gera  jpg/2026-12/<mesmo nome>.jpg  (fundo branco onde houver transparência, qualidade 92).
Os links públicos ficam:
  https://raw.githubusercontent.com/gustavosilveira-ui/gpsbi-instagram/main/jpg/AAAA-MM/arquivo.jpg
"""
import sys
from pathlib import Path
from PIL import Image

raiz = Path(__file__).resolve().parent.parent
for pasta in sys.argv[1:] or ["posts"]:
    origem = (raiz / pasta).resolve()
    for png in sorted(origem.rglob("*.png")):
        rel = png.relative_to(raiz / "posts")
        destino = raiz / "jpg" / rel.with_suffix(".jpg")
        destino.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(png)
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            fundo = Image.new("RGB", im.size, (255, 255, 255))
            fundo.paste(im, mask=im.split()[-1])
            im = fundo
        else:
            im = im.convert("RGB")
        im.save(destino, "JPEG", quality=92, optimize=True)
        print(destino.relative_to(raiz))
