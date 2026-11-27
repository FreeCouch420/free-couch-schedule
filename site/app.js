'use strict';
const gallery = document.getElementById('gallery');
function mediaSrc(path) {
  try {
    const url = new URL(path, location.href);
    const hostOK = url.protocol === 'https:' || (url.protocol === 'http:' && url.hostname === 'localhost');
    // Do not fetch external images or permit encoded paths outside our site.
    return hostOK && url.origin === location.origin && url.pathname.startsWith(new URL('./media/', location.href).pathname) ? url.href : null;
  } catch (_) { return null; }
}
async function load() {
  try {
    const response = await fetch('./data/schedules.json', { cache: 'no-store' });
    if (!response.ok) throw new Error('Schedule data unavailable');
    const data = await response.json();
    if (!Array.isArray(data.items) || !data.items.length) return;
    const item = data.items[0];
    if (!Array.isArray(item.images) || !item.images.length) return;
    const article = document.createElement('article');
    const heading = document.createElement('h2');
    heading.textContent = 'CURRENT SCHEDULE';
    article.appendChild(heading);
    item.images.forEach((name, i) => {
      const src = mediaSrc(name);
      if (!src) return;
      const figure = document.createElement('figure');
      const img = document.createElement('img');
      img.src = src;
      img.alt = 'Free Couch stream schedule image ' + (i + 1);
      img.loading = i === 0 ? 'eager' : 'lazy';
      figure.appendChild(img);
      article.appendChild(figure);
    });
    if (!article.querySelector('img')) return;
    gallery.replaceChildren(article);
  } catch (error) {
    console.warn('Free Couch schedule gallery:', error.message);
  }
}
load();
