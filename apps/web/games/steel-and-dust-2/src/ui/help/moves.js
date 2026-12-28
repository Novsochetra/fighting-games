import { heroById } from '../../data/heroes.js';
import { DEMO_HEROES } from '../../data/move-demos/index.js';
import { TECHNIQUE_ORDER } from '../../data/move-list.js';
import { styleOf } from '../../data/styles/index.js';
import { shownWeapon } from '../../data/weapons/own-weapon.js';
import { heroTabs } from './demo-page.js';
import { touchWords } from './key-label.js';
import { moveDemosHtml } from './move-demos.js';

const weaponSummary = ({ name, description }) =>
  `<p class="wmeta"><b>${name}.</b> ${description}</p>`;

function styleSummary(heroId) {
  const style = styleOf(heroId);
  const hero = heroById(heroId);
  const techniques = TECHNIQUE_ORDER.map((id) => style.techniques[id].name).join(', ');

  return `<p class="wmeta"><b>${hero.name}: ${style.name}.</b> ${style.summary} Own techniques: ${techniques}.</p>`;
}

const triesHtml = (combos, touch) =>
  combos.map((combo) => `<p class="try"><b>TRY</b>${touchWords(combo, touch)}</p>`).join('');

export function movesHtml({ heroId, demoId, touch }) {
  const hero = heroById(heroId);
  const weapon = shownWeapon(hero, hero.weapon);

  const tabs = heroTabs(DEMO_HEROES, heroId);
  const summary = styleSummary(heroId) + weaponSummary(weapon);
  const tries = triesHtml(styleOf(heroId).tryCombos ?? weapon.tryCombos, touch);

  return tabs + moveDemosHtml({ heroId, demoId, touch }) + summary + tries;
}
