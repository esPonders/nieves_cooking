"""Genera los datos de la web a partir de los archivos de recetas."""
from pathlib import Path
import json
import re
import sys
import unicodedata
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
FIELDS = {
    'Descripción': 'description', 'Comensales': 'servings',
    'Preparación': 'preparation', 'Cocción': 'cooking', 'Remojo': 'soaking',
    'Imagen': 'image', 'Fuente de la imagen': 'source', 'Nota': 'note',
}


def slug(text):
    normalized = unicodedata.normalize('NFD', text)
    normalized = ''.join(c for c in normalized if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', normalized).strip('-')


def read_recipe(path):
    text = path.read_text(encoding='utf-8')
    title = re.search(r'^#\s+(.+?)\s*$', text, re.M)
    if not title:
        raise ValueError(f'{path.name}: falta el título (# Nombre).')
    sections = re.split(r'^##\s+(.+?)\s*$', text, flags=re.M)
    pairs = list(zip(sections[1::2], sections[2::2]))
    if len({key for key, _ in pairs}) != len(pairs):
        raise ValueError(f'{path.name}: hay secciones duplicadas.')
    sections = dict(pairs)
    for name in ('Datos', 'Ingredientes', 'Preparación'):
        if name not in sections:
            raise ValueError(f'{path.name}: falta la sección «{name}».')
    data = {}
    for line in sections['Datos'].splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(r'-\s+([^:]+):\s*(.*?)\s*', line)
        if not match or match[1] not in FIELDS or not match[2]:
            raise ValueError(f'{path.name}: dato incorrecto o vacío: {line}')
        if match[1] in data:
            raise ValueError(f'{path.name}: dato duplicado: {match[1]}')
        data[match[1]] = match[2]
    missing = [key for key in FIELDS if key not in data]
    if missing:
        raise ValueError(f"{path.name}: faltan datos: {', '.join(missing)}")
    if not data['Comensales'].isdigit() or int(data['Comensales']) < 1:
        raise ValueError(f'{path.name}: Comensales debe ser un número entero positivo.')
    for field in ('Imagen', 'Fuente de la imagen'):
        url = urlparse(data[field])
        if url.scheme not in ('http', 'https') or not url.netloc:
            raise ValueError(f'{path.name}: {field} debe ser una dirección http o https completa.')
    ingredients = []
    for line in sections['Ingredientes'].splitlines():
        if line.strip():
            match = re.fullmatch(r'-\s+(.+\S|\S)\s*', line)
            if not match:
                raise ValueError(f'{path.name}: ingrediente incorrecto: {line}')
            ingredients.append(match[1])
    steps = []
    for line in sections['Preparación'].splitlines():
        if line.strip():
            match = re.fullmatch(r'(\d+)\.\s+(.+\S|\S)\s*', line)
            if not match or int(match[1]) != len(steps) + 1:
                raise ValueError(f'{path.name}: paso incorrecto o fuera de orden: {line}')
            steps.append(match[2])
    if not ingredients or not steps:
        raise ValueError(f'{path.name}: debe tener ingredientes y pasos de preparación.')
    recipe = {'title': title[1].strip()}
    recipe.update({FIELDS[key]: (int(value) if key == 'Comensales' else value) for key, value in data.items()})
    recipe.update(ingredients=ingredients, steps=steps)
    return recipe


def main():
    files = sorted((ROOT / 'Recetas').glob('*.md'))
    if not files:
        raise ValueError('No hay archivos de recetas en la carpeta Recetas.')
    recipes = [read_recipe(path) for path in files]
    slugs = [slug(r['title']) for r in recipes]
    if any(not item for item in slugs) or len(slugs) != len(set(slugs)):
        raise ValueError('Los títulos de las recetas deben generar direcciones únicas.')
    (ROOT / 'recetas.js').write_text('window.RECETAS = ' + json.dumps(recipes, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(f'Error al preparar las recetas: {exc}')
