const grid = document.querySelector('#recipe-grid');
const dialog = document.querySelector('#recipe-dialog');
const content = document.querySelector('#dialog-content');
const escapeHtml = text => text.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const slug = title => title.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
let returnFocus = null;
const sorted = [...window.RECETAS].sort((a, b) => a.title.localeCompare(b.title, 'es'));
sorted.forEach(recipe => {
  const card = document.createElement('article');
  card.className = 'card';
  card.innerHTML = `<a class="card-button" href="#${slug(recipe.title)}" aria-label="Ver receta de ${escapeHtml(recipe.title)}"><div class="card-image"><img src="${escapeHtml(recipe.image)}" alt="" loading="lazy"><span class="card-tag">RECETA DE CASA</span></div><div class="card-content"><span class="card-kicker">DE LA COCINA DE NIEVES</span><h3>${escapeHtml(recipe.title)}</h3><p>${escapeHtml(recipe.description)}</p><span class="card-link">Ver receta</span></div></a>`;
  card.querySelector('a').addEventListener('click', event => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    returnFocus = event.currentTarget;
    history.pushState({ recipeOpened: true }, '', '#' + slug(recipe.title));
    showRecipe(recipe);
  });
  grid.append(card);
});
function showRecipe(recipe) {
    content.innerHTML = `<div class="dialog-hero"><img src="${escapeHtml(recipe.image)}" alt=""><div><p class="eyebrow">DE LA COCINA DE NIEVES</p><h2 id="dialog-title" tabindex="-1">${escapeHtml(recipe.title)}</h2><p>${escapeHtml(recipe.description)}</p></div></div><div class="recipe-meta" aria-label="Datos de la receta"><div><strong>COMENSALES</strong><span>4 personas</span></div><div><strong>PREPARACIÓN</strong><span>${escapeHtml(recipe.preparation)}</span></div><div><strong>COCCIÓN</strong><span>${escapeHtml(recipe.cooking)}</span></div><div><strong>REMOJO</strong><span>${escapeHtml(recipe.soaking)}</span></div></div><p class="estimate">Cantidades y tiempos orientativos para cuatro personas: Nieves cocina a ojo. Ajústalos según el gusto, los ingredientes y la olla.</p><div class="recipe-body"><div><h3>Ingredientes</h3><ul>${recipe.ingredients.map(item => `<li>${escapeHtml(item)}</li>`).join('')}</ul></div><div><h3>Preparación</h3><ol>${recipe.steps.map(step => `<li>${escapeHtml(step)}</li>`).join('')}</ol></div></div><p class="recipe-note">${escapeHtml(recipe.note)}</p><p class="credit">Imagen ilustrativa · <a href="${escapeHtml(recipe.source)}" target="_blank" rel="noopener noreferrer">Ver fuente de la fotografía</a></p>`;
    if (!dialog.open) dialog.showModal();
    content.querySelector('#dialog-title').focus();
}
function syncRecipe() {
  const recipe = sorted.find(item => '#' + slug(item.title) === location.hash);
  if (recipe) showRecipe(recipe);
  else if (dialog.open) {
    dialog.close();
    if (returnFocus) returnFocus.focus();
  }
}
function closeRecipe() {
  if (history.state && history.state.recipeOpened) {
    history.back();
  } else {
    dialog.close();
    if (sorted.some(item => '#' + slug(item.title) === location.hash)) {
      history.replaceState(null, '', location.pathname + location.search);
    }
    if (returnFocus) returnFocus.focus();
  }
}
dialog.querySelector('.close').addEventListener('click', closeRecipe);
dialog.addEventListener('click', event => { if (event.target === dialog) closeRecipe(); });
dialog.addEventListener('keydown', event => { if (event.key === 'Escape') { event.preventDefault(); closeRecipe(); } });
dialog.addEventListener('cancel', event => { event.preventDefault(); closeRecipe(); });
window.addEventListener('popstate', syncRecipe);
window.addEventListener('hashchange', syncRecipe);
syncRecipe();
