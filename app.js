const grid = document.querySelector('#recipe-grid');
const escapeHtml = text => text.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const slug = title => title.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const sorted = [...window.RECETAS].sort((a, b) => a.title.localeCompare(b.title, 'es'));
const oldRecipe = sorted.find(recipe => '#' + slug(recipe.title) === location.hash);
if (oldRecipe) location.replace('receta.html?plato=' + encodeURIComponent(slug(oldRecipe.title)));
sorted.forEach(recipe => {
  const card = document.createElement('article');
  card.className = 'card';
  card.innerHTML = `<a class="card-button" href="receta.html?plato=${slug(recipe.title)}" aria-label="Ver receta de ${escapeHtml(recipe.title)}"><div class="card-image"><img src="${escapeHtml(recipe.image)}" alt="" loading="lazy"><span class="card-tag">RECETA DE CASA</span></div><div class="card-content"><span class="card-kicker">DE LA COCINA DE NIEVES</span><h3>${escapeHtml(recipe.title)}</h3><p>${escapeHtml(recipe.description)}</p><span class="card-link">Ver receta</span></div></a>`;
  grid.append(card);
});
