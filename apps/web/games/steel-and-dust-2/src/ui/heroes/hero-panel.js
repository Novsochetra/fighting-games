import { HEROES } from '../../data/heroes.js';
import { partnerPickStart } from '../coop/coop-actions.js';
import { turnCarousel } from './hero-carousel.js';

// a url() inside a custom property resolves against the stylesheet, so the page's folder is added here
function pageFolder(baseUri) {
  return baseUri.replace(/[^/]*([?#].*)?$/, '');
}

function heroCardHtml(hero, { picked, folder }) {
  const art = (path) => `url(${folder}${path})`;

  return `<button class="hero-card${picked ? ' picked' : ''}" data-act="hero-${hero.id}"
    data-hero="${hero.id}" style="--idle: ${art(hero.cards.side)}; --win: ${art(hero.cards.middle)}">
    <span class="hero-art" aria-hidden="true"></span>
    <span class="hero-info">
      <span class="hero-name">${hero.name}</span>
    </span>
  </button>`;
}

const COOP_HEADINGS = {
  player: 'Player 1: choose your hero',
  partner: 'Player 2: choose your hero',
};

function heading(game, seat) {
  if (game.mode === 'over') {
    return 'Continue as';
  }

  return COOP_HEADINGS[seat.picking] ?? 'Choose your hero';
}

// the Shade a list opens on: the last one played, or for Player 2 one Player 1 did not pick
const pickedId = (game, seat) =>
  seat.picking === 'partner' ? partnerPickStart(game) : game.settings.hero;

// the heroes in a looping carousel, opening on the last one played; after a fall the same list asks
// which hero fights on, and a run for two asks it once for each player
export function createHeroPanel({ list, game, seat }) {
  let slots = null;

  return {
    build() {
      const folder = pageFolder(list.ownerDocument.baseURI);
      const picked = pickedId(game, seat);
      list.closest('.box').querySelector('h2').textContent = heading(game, seat);
      list.innerHTML = HEROES.map((hero) =>
        heroCardHtml(hero, { picked: hero.id === picked, folder }),
      ).join('');
      slots = null;
    },

    firstSelected: () =>
      Math.max(
        0,
        HEROES.findIndex((hero) => hero.id === pickedId(game, seat)),
      ),

    // Back is selected past the last card, and the carousel stays where it is
    focus(index) {
      if (index < HEROES.length) {
        slots = turnCarousel([...list.children], index, slots);
      }
    },
  };
}
