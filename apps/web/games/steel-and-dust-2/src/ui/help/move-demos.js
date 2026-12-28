import { moveDemosOf } from '../../data/move-demos/moves.js';
import { pickDemo } from '../../data/move-demos/index.js';
import { heroMoves } from '../../data/styles/index.js';
import { demoPage, keysOf } from './demo-page.js';
import { moveNotes, ultimateNotes } from './move-notes.js';

const KINDS = [
  ['light', 'Light'],
  ['heavy', 'Heavy'],
  ['air', 'Dash and air'],
  ['special', 'Special moves'],
  ['ultimate', 'Ultimate'],
];

// the move list's own words for the input ("Air J", "hold K to max"), where the keys lit over them
// do not say the same already
function inputHtml({ steps }, { input }, touch) {
  const lit = steps.map((step) => keysOf(step, touch)).join(' ');

  return lit === input ? '' : `${input}<br>`;
}

const aboutHtml = (demo, notes, touch) =>
  `${inputHtml(demo, notes, touch)}Damage <b>${notes.damage}</b><br><span class="demo-tags">${notes.tags}</span>`;

export function moveDemosHtml({ heroId, weaponId, demoId, touch }) {
  const moves = heroMoves(heroId, weaponId);
  const notesOf = ({ id }) =>
    id === 'ult' ? ultimateNotes(heroId, touch) : moveNotes(id, moves[id], touch);

  const demos = moveDemosOf(heroId, weaponId).map((demo) => ({
    ...demo,
    note: demo.id === 'ult' ? null : notesOf(demo).damage,
  }));
  const picked = pickDemo(demos, demoId);

  const about = aboutHtml(picked, notesOf(picked), touch);

  return demoPage({ kinds: KINDS, demos, picked, about, touch });
}
