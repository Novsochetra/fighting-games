import { steersWithDpad } from '../../data/skins/skins.js';
import { combosHtml } from './combos.js';
import { controlDemosHtml, controlsHtml } from './controls.js';
import { demoShown, heroShown } from './demo-shown.js';
import { movesHtml } from './moves.js';
import { soundTestHtml } from './sound-test.js';
import { tipsHtml } from './tips.js';

const TABS = [
  ['controls', 'Controls'],
  ['combos', 'Combos'],
  ['moves', 'Moves'],
  ['tips', 'Tips'],
  ['sounds', 'Sounds'],
];

function bodyHtml(state, { game, ui, layout }) {
  const touch = ui.isTouchOn();
  const ownHeroId = game.settings.hero;
  const shown = { heroId: heroShown(state, ownHeroId), demoId: state.demo, touch };
  const bodies = {
    controls: () =>
      controlDemosHtml(shown) +
      controlsHtml({ touch, stick: game.settings.stick, dpad: steersWithDpad(layout.padLayout()) }),

    combos: () => combosHtml(shown),
    moves: () => movesHtml({ ...shown, ownHeroId }),
    tips: tipsHtml,
    sounds: soundTestHtml,
  };

  return bodies[state.tab]();
}

const PICKS = [
  ['tab', (tab) => ({ tab, demo: null, toPicture: false })],
  ['demoHero', (demoHero) => ({ demoHero, demo: null, toPicture: true })],
  ['demo', (demo) => ({ demo, toPicture: true })],
];

// on a phone the heroes are one row that scrolls sideways, and a page built again starts at its left end
function showPickedHero(body) {
  const row = body.querySelector('.hero-tabs');
  if (!row) {
    return;
  }

  const picked = row.querySelector('[aria-selected="true"]');
  row.scrollLeft = picked.offsetLeft - (row.clientWidth - picked.offsetWidth) / 2;
}

export function createHelpPanel({ tabs, body, game, ui, layout, demoStage }) {
  const state = { tab: 'controls', demoHero: null, demo: null, toPicture: false };

  return {
    state,

    pick(button) {
      const [key, change] = PICKS.find(([name]) => button.dataset[name]) ?? [];
      if (key) {
        Object.assign(state, change(button.dataset[key]));
      }

      return Boolean(key);
    },

    leave() {
      Object.assign(state, { demo: null, toPicture: false });
      demoStage.clear();
    },

    build() {
      tabs.innerHTML = TABS.map(
        ([id, label]) =>
          `<button type="button" role="tab" data-tab="${id}" aria-selected="${id === state.tab}">${label}</button>`,
      ).join('');
      body.innerHTML = bodyHtml(state, { game, ui, layout });
      showPickedHero(body);

      const shown = demoShown(state, game.settings.hero);
      if (shown) {
        demoStage.show(body, shown);
      } else {
        demoStage.clear();
      }

      // on a phone the picture is out of sight from the list under it, and on its side from the heroes
      // over it too, so a pick brings it back
      if (shown && state.toPicture) {
        body.querySelector('.demo-show').scrollIntoView({ block: 'nearest' });
      }
    },
  };
}
