import { heroById } from '../../data/heroes.js';
import { steersWithDpad } from '../../data/skins/skins.js';
import { demosShown } from './demo-shown.js';
import { tipsHtml, twoPlayersHtml } from './help-cards.js';
import { controlsHtml } from './help-controls.js';
import { heroFace } from './help-faces.js';
import { heroHtml } from './help-hero.js';
import { hubHtml } from './help-hub.js';
import { rosterHtml } from './help-roster.js';
import { deviceOf } from './key-label.js';

export const HELP_PAGES = {
  hub: { title: 'How to play', tabs: [] },
  controls: {
    title: 'Controls',
    parent: 'hub',
    tabs: [
      ['touch', 'Touch'],
      ['keys', 'Keys'],
      ['pad', 'Pad'],
      ['two', '2P'],
    ],
  },
  heroes: { title: 'Heroes', parent: 'hub', tabs: [] },
  hero: {
    parent: 'heroes',
    tabs: [
      ['combos', 'Combos'],
      ['moves', 'Moves'],
      ['special', 'Special'],
    ],
  },
  tips: {
    title: 'Tips',
    parent: 'hub',
    tabs: [
      ['basics', 'Basics'],
      ['enemies', 'Enemies'],
      ['bosses', 'Bosses'],
    ],
  },
};

export const firstTab = (page, ui) =>
  page === 'controls' ? deviceOf(ui) : HELP_PAGES[page].tabs[0]?.[0];

function titleHtml({ page }, heroId) {
  const hero = heroById(heroId);

  return HELP_PAGES[page].title ?? `${heroFace(hero, 'small')}<span>${hero.name}</span>`;
}

const tabsHtml = ({ page, tab }) =>
  HELP_PAGES[page].tabs
    .map(
      ([id, label]) =>
        `<button type="button" role="tab" data-help-tab="${id}" aria-selected="${id === tab}">${label}</button>`,
    )
    .join('');

const BODIES = {
  hub: hubHtml,
  heroes: ({ ownHeroId }) => rosterHtml(ownHeroId),
  hero: heroHtml,
  tips: ({ tab, device }) => tipsHtml(tab, device),

  controls: (shown) =>
    shown.demo ? controlsHtml({ ...shown, device: shown.tab }) : twoPlayersHtml(),
};

export function helpPage(state, { game, ui, layout }) {
  const { settings } = game;
  const heroId = heroById(state.heroId ?? settings.hero).id;
  const { demos, demo } = demosShown(state, heroId);

  const steering = { stick: settings.stick, dpad: steersWithDpad(layout.padLayout()) };
  const shown = {
    tab: state.tab,
    heroId,
    ownHeroId: heroById(settings.hero).id,
    demos,
    demo,
    steering,
    device: deviceOf(ui),
  };

  return {
    title: titleHtml(state, heroId),
    tabs: tabsHtml(state),
    body: BODIES[state.page](shown),
    heroId,
    demo,
  };
}
