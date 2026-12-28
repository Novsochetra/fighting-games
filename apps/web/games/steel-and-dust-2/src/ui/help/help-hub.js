import { heroById } from '../../data/heroes.js';
import { foeFace, heroFace } from './help-faces.js';
import { buttonWords, keycap } from './key-label.js';

const keysArt = (device) =>
  ['J', 'Space', 'Shift'].map((key) => keycap(buttonWords(key, device))).join('');

function heroesArt(ownHeroId) {
  const [left, right] = ['ember', 'bokator', 'moss'].filter((id) => id !== ownHeroId);

  return [left, ownHeroId, right].map((id) => heroFace(heroById(id))).join('');
}

const foesArt = () => [6, 4, 8].map(foeFace).join('');

function tileHtml({ page, title, text, art }) {
  return `<button type="button" class="help-tile" data-page="${page}">
    <span class="help-art">${art}</span>
    <b>${title}</b>
    <span class="help-words">${text}</span>
  </button>`;
}

export function hubHtml({ ownHeroId, device }) {
  const tiles = [
    {
      page: 'controls',
      title: 'Controls',
      text: 'What every button does',
      art: keysArt(device),
    },
    {
      page: 'heroes',
      title: 'Heroes',
      text: 'Watch every move and combo',
      art: heroesArt(ownHeroId),
    },
    { page: 'tips', title: 'Tips', text: 'How to beat each enemy', art: foesArt() },
  ];

  return `<div class="help-hub">${tiles.map(tileHtml).join('')}</div>`;
}
