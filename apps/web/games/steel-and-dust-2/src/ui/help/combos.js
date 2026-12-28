import { DEMO_HEROES, demosOf, pickDemo } from '../../data/move-demos/index.js';
import { demoPage, heroTabs } from './demo-page.js';
import { touchWords } from './key-label.js';

const KINDS = [
  ['combo', 'Combos'],
  ['special', 'Special moves'],
  ['ultimate', 'Ultimate'],
];

export function combosHtml({ heroId, demoId, touch }) {
  const demos = demosOf(heroId);
  const picked = pickDemo(demos, demoId);
  const about = touchWords(picked.tip, touch);

  return heroTabs(DEMO_HEROES, heroId) + demoPage({ kinds: KINDS, demos, picked, about, touch });
}
