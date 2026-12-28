import { heroById } from '../../data/heroes.js';
import { DEMO_HEROES } from '../../data/move-demos/index.js';
import { heroFace } from './help-faces.js';

const OWN = 0;

const cardHtml = (hero) =>
  `<button type="button" class="help-card" data-help-hero="${hero.id}">${heroFace(hero)}<span>${hero.name}</span></button>`;

function ownCardHtml(hero) {
  return `<button type="button" class="help-own" data-help-hero="${hero.id}">
    ${heroFace(hero, 'big')}
    <span class="help-own-words">
      <small>Your hero</small>
      <b>${hero.name}</b>
      <span class="help-words">${hero.tagline}</span>
    </span>
  </button>`;
}

export function rosterHtml(ownHeroId) {
  const own = heroById(ownHeroId);
  const others = DEMO_HEROES.filter(({ id }) => id !== own.id);

  return `<div class="scroll help-roster">
    ${ownCardHtml(own)}
    <div class="help-cards">${others.map(cardHtml).join('')}</div>
  </div>`;
}

// the item a key up or down goes to, as the player's own hero stands over the rows of the others and
// Back comes last
export function rosterRow({ index, step, columns, count }) {
  const back = count - 1;

  if (index === OWN) {
    return step > 0 ? OWN + 1 : back;
  }

  if (index === back) {
    return step > 0 ? OWN : back - 1;
  }

  const next = index + step * columns;

  return next < OWN + 1 ? OWN : Math.min(next, back);
}
