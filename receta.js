const content = document.querySelector('#recipe-content');
const escapeHtml = text => text.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const slug = title => title.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const sorted = [...window.RECETAS].sort((a, b) => a.title.localeCompare(b.title, 'es'));
const recipe = sorted.find(item => slug(item.title) === new URLSearchParams(location.search).get('plato'));
if (recipe) {
  document.title = recipe.title + ' · La cocina de Nieves';
    content.innerHTML = `<div class="dialog-hero"><img src="${escapeHtml(recipe.image)}" alt=""><div><p class="eyebrow">DE LA COCINA DE NIEVES</p><h1 class="recipe-page-title">${escapeHtml(recipe.title)}</h1><p>${escapeHtml(recipe.description)}</p></div></div><div class="recipe-meta" aria-label="Datos de la receta"><div><strong>COMENSALES</strong><span>${recipe.servings} ${recipe.servings === 1 ? 'persona' : 'personas'}</span></div><div><strong>PREPARACIÓN</strong><span>${escapeHtml(recipe.preparation)}</span></div><div><strong>COCCIÓN</strong><span>${escapeHtml(recipe.cooking)}</span></div><div><strong>REMOJO</strong><span>${escapeHtml(recipe.soaking)}</span></div></div><p class="estimate">Cantidades y tiempos orientativos para ${recipe.servings} ${recipe.servings === 1 ? 'persona' : 'personas'}: Nieves cocina a ojo. Ajústalos según el gusto, los ingredientes y la olla.</p><div class="recipe-body"><div><h2>Ingredientes</h2><ul>${recipe.ingredients.map(item => `<li>${escapeHtml(item)}</li>`).join('')}</ul></div><div><h2>Preparación</h2><ol>${recipe.steps.map(step => `<li>${escapeHtml(step)}</li>`).join('')}</ol></div></div><p class="recipe-note">${escapeHtml(recipe.note)}</p><p class="credit">Imagen ilustrativa · <a href="${escapeHtml(recipe.source)}" target="_blank" rel="noopener noreferrer">Ver fuente de la fotografía</a></p>`;
} else {
  content.innerHTML = '<div class="recipe-missing"><h1>No encontramos esa receta</h1><p>Vuelve al recetario para elegir un plato.</p></div>';
}
