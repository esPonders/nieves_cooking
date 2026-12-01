# La cocina de Nieves

Un recetario familiar desde Almagro. La web es estática y se puede revisar abriendo `index.html` en un navegador; no necesita instalación. Las fotografías son ilustrativas y se cargan desde sus páginas de origen, por lo que necesitan conexión a internet.

## Actualizar recetas

Los textos están en la carpeta `Recetas/`. Tras modificar una receta existente, ejecuta desde la raíz del proyecto:

```sh
python3 scripts/generar.py
```

El comando actualiza `recetas.js`, que usa la web. Para añadir un plato nuevo, crea su archivo Markdown con las secciones «Ingredientes» y «Preparación», añade su información en `meta` y sus cantidades y tiempos en `orientaciones` dentro de `scripts/generar.py` y vuelve a ejecutar el comando.

## Publicación con GitHub Pages

La web está preparada para GitHub Pages. Después de subir los cambios a la rama `main`, en el repositorio de GitHub abre **Settings → Pages** y elige **GitHub Actions** como fuente. El flujo de `.github/workflows/pages.yml` publicará la web automáticamente. La dirección predeterminada de este repositorio sería `https://esponders.github.io/nieves_cooking/` si Pages está habilitado y disponible para el repositorio.

Para usar un dominio propio, hay que disponer de él, configurarlo en **Settings → Pages** y ajustar sus registros DNS siguiendo la documentación de GitHub. No se debe añadir un archivo `CNAME` hasta conocer el dominio elegido.
