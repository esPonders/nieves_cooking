"""Prepara una copia de la web con versiones basadas en el contenido."""
from hashlib import sha256
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parent.parent
PAGES = ('index.html', 'recetario.html', 'receta.html', 'almagro.html')
ASSETS = ('estilos.css', 'app.js', 'receta.js', 'recetas.js')


def prepare(destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    versions = {}
    for name in ASSETS:
        source = ROOT / name
        versions[name] = sha256(source.read_bytes()).hexdigest()[:16]
        shutil.copyfile(source, destination / name)
    pattern = re.compile(r'(?P<prefix>\b(?:src|href)=["\'])(?P<name>' + '|'.join(re.escape(name) for name in ASSETS) + r')(?:\?[^"\']*)?(?P<quote>["\'])')
    for name in PAGES:
        page = (ROOT / name).read_text(encoding='utf-8')
        page = pattern.sub(lambda match: f"{match['prefix']}{match['name']}?v={versions[match['name']]}{match['quote']}", page)
        (destination / name).write_text(page, encoding='utf-8')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Uso: python3 scripts/preparar_web.py <directorio-de-salida>')
    output = Path(sys.argv[1]).resolve()
    if output == ROOT:
        raise SystemExit('El directorio de salida debe ser distinto de la raíz del proyecto.')
    prepare(output)
