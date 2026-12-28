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
    moves: () => movesHtml({ ...shown, weaponId: state.weapon, ownHeroId }),
    tips: tipsHtml,
    sounds: soundTestHtml,
  };

  return bodies[state.tab]();
}

const PICKS = [
  ['tab', (tab) => ({ tab, demo: null })],
  ['w', (weapon) => ({ weapon })],
  ['demoHero', (demoHero) => ({ demoHero, demo: null })],
  ['demo', (demo) => ({ demo })],
];

export function createHelpPanel({ tabs, body, game, ui, layout, demoStage }) {
  const state = { tab: 'controls', weapon: 'fists', demoHero: null, demo: null };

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
      state.demo = null;
      demoStage.clear();
    },

    build() {
      tabs.innerHTML = TABS.map(
        ([id, label]) =>
          `<button type="button" role="tab" data-tab="${id}" aria-selected="${id === state.tab}">${label}</button>`,
      ).join('');
      body.innerHTML = bodyHtml(state, { game, ui, layout });

      const shown = demoShown(state, game.settings.hero);
      if (shown) {
        demoStage.show(body, shown);
      } else {
        demoStage.clear();
      }

      // on a phone the list is under the picture, so a pick from it brings the picture back in sight
      if (shown && state.demo) {
        body.querySelector('.demo-show').scrollIntoView({ block: 'nearest' });
      }
    },
  };
}
