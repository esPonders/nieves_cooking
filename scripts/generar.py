from pathlib import Path
import json, re

root = Path(__file__).resolve().parent.parent
meta = {
    'Cocido': ('Un caldo de los de siempre, con garbanzos y toda la sustancia.', 'https://static.itdg.com.br/images/1200-630/8b224e6cb305aa2d146148601c041476/231641-original.jpg', 'https://www.tudogostoso.com.br/receita/180966-garbanzo-cozido-espanhol.html'),
    'Lentejas': ('Con su majao, jamón y morcilla añadida al final.', 'https://static.independent.co.uk/s3fs-public/thumbnails/image/2010/02/17/18/322985.jpg?width=1200', 'https://www.independent.co.uk/life-style/food-and-drink/recipes/lentils-with-morcilla-1902593.html'),
    'Gachas de pitos': ('Harina de almortas, pimentón y una sartén para compartir.', 'https://imag.bonviveur.es/articulos/gachas-manchegas.jpg', 'https://www.bonviveur.es/gastroteca/las-gachas-logotipo-de-la-mancha'),
    'Potaje': ('Habichuelas, patatas y un buen majao hecho con calma.', 'https://www.restaurantlamarina.com/webfiles/lamarina/gastronomia/38/0.webp', 'https://www.restaurantlamarina.com/'),
}
# Cantidades orientativas para cuatro personas; los pasos originales se conservan.
orientaciones = {
    'Cocido': {
        'cantidades': ['400 g de garbanzos secos', '1 hueso de jamón', '100 g de jamón', '250 g de espinazo fresco', '300 g de costillar', '150 g de tocino', '2 patatas medianas', 'Unas hebras de azafrán', 'Sal al gusto'],
        'preparacion': '15 min', 'coccion': '30–40 min a presión, más las patatas', 'remojo': '8–12 h, si los garbanzos son secos',
        'nota': 'Tiempo orientativo para garbanzos remojados, contado desde que la olla alcanza la presión; varía según la olla y la legumbre. No incluye la despresurización ni la cocción de las patatas. Sigue el manual de tu olla y comprueba que garbanzos, carnes y patatas estén tiernos; si hace falta, continúa la cocción.'
    },
    'Lentejas': {
        'cantidades': ['320 g de lentejas secas', '1 hueso de jamón', '100 g de jamón serrano', '1 morcilla', '1 tomate', '1 hoja de laurel', '1 cebolla', '1 pimiento morrón', 'Unas ramas de perejil', 'Unas hebras de azafrán', '2 dientes de ajo', 'Sal al gusto'],
        'preparacion': '15 min', 'coccion': '1 h 15 min–1 h 45 min en olla convencional', 'remojo': 'Según la variedad de lenteja',
        'nota': 'La cocción incluye aproximadamente 30 minutos para el hueso; el tiempo restante depende de la variedad y la olla. Añade la morcilla cinco minutos antes del final.'
    },
    'Gachas de pitos': {
        'cantidades': ['4 dientes de ajo', '1 guindilla (opcional)', '2 chorizos', '200 g de torreznos', '4 cucharadas de aceite de oliva', 'Sal al gusto', '100 g de harina de almortas', '1 cucharadita de pimentón de la Vera', '500–600 ml de agua, aproximadamente'],
        'preparacion': '10 min', 'coccion': '20–30 min aproximadamente', 'remojo': 'No necesita',
        'nota': 'El agua es una cantidad inicial orientativa: ajústala a la textura ligeramente cremosa que se busca. El consumo de almortas debe ser esporádico, según la AESAN.'
    },
    'Potaje': {
        'cantidades': ['400 g de judías o habichuelas secas', '2 patatas medianas', '200 g de tocino magro', '1 chorizo', '1 morcilla de cebolla', '1 hoja de laurel', '2 cucharadas de aceite', '1 cebolla', '1 pimiento morrón', '2 dientes de ajo', 'Unas ramas de perejil', 'Unas hebras de azafrán', 'Sal al gusto'],
        'preparacion': '15 min', 'coccion': '25–30 min a presión, más las patatas', 'remojo': '6–12 h',
        'nota': 'Cambia el agua del remojo. El tiempo a presión es orientativo y se cuenta desde que la olla alcanza la presión; varía según la olla y las judías. No incluye la despresurización ni la cocción de las patatas. Sigue el manual de tu olla y comprueba que las judías estén bien cocidas y tiernas; si hace falta, continúa la cocción.'
    },
}
recipes = []
for title, (description, image, source) in meta.items():
    content = (root / 'Recetas' / f'{title}.md').read_text(encoding='utf-8')
    sections = content.split('## Preparación', 1)
    ingredients = re.findall(r'^- (.+)$', sections[0], re.M)
    steps = re.findall(r'^\d+\. (.+)$', sections[1], re.M)
    if not ingredients or not steps:
        raise ValueError(f'No se pudieron leer ingredientes o pasos de {title}')
    info = orientaciones[title]
    if len(ingredients) != len(info['cantidades']):
        raise ValueError(f'Revisa las cantidades de {title}')
    recipes.append(dict(title=title, description=description, image=image, source=source, ingredients=info['cantidades'], steps=steps, preparation=info['preparacion'], cooking=info['coccion'], soaking=info['remojo'], note=info['nota']))
(root / 'recetas.js').write_text('window.RECETAS = ' + json.dumps(recipes, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
