import { heroById } from '../../data/heroes.js';
import { MOVE_INPUTS } from '../../data/move-list.js';
import { ownMoves, styleOf } from '../../data/styles/index.js';
import { ultimateOf } from '../../data/ultimates/index.js';
import { shownWeapon } from '../../data/weapons/own-weapon.js';
import { demoPage } from './demo-page.js';
import { buttonWords } from './key-label.js';
import { keyRuns, runsText } from './key-runs.js';
import { damageOf, tagsOf } from './move-notes.js';

const GROUPS = {
  combos: [['combo', '']],
  moves: [
    ['light', 'Light'],
    ['heavy', 'Heavy'],
    ['air', 'Dash and air'],
  ],
  special: [
    ['special', ''],
    ['ultimate', 'Ultimate'],
  ],
};

const damageHtml = (damage) => (damage ? `<b class="demo-hurt">${damage}</b>` : '');

function rowOf({ id, name, steps }, moves, device) {
  const input = MOVE_INPUTS[id]
    ? buttonWords(MOVE_INPUTS[id], device)
    : runsText(keyRuns(steps, device));

  return { id, name, input, aside: damageHtml(moves[id] && damageOf(moves[id])) };
}

const noteHtml = ([title, text]) => `<p><b>${title}.</b> ${text}</p>`;

function heroNotes(heroId) {
  const hero = heroById(heroId);
  const style = styleOf(heroId);
  const weapon = shownWeapon(hero, hero.weapon);
  const ultimate = ultimateOf(heroId);
  const notes = [
    [style.name, style.summary],
    [weapon.name, weapon.description],
    [ultimate.name, `Damage: ${ultimate.damageText}.`],
  ];

  return `<div class="demo-notes">${notes.map(noteHtml).join('')}</div>`;
}

export function heroHtml({ heroId, tab, demos, demo, device }) {
  const moves = ownMoves(heroId);
  const groups = GROUPS[tab].map(([kind, title]) => ({
    title,
    rows: demos.filter((one) => one.kind === kind).map((one) => rowOf(one, moves, device)),
  }));
  const move = moves[demo.id];

  return demoPage({
    demo,
    damage: move && damageOf(move),
    about: demo.tip ? buttonWords(demo.tip, device) : tagsOf(move),
    groups,
    foot: tab === 'special' ? heroNotes(heroId) : '',
    device,
  });
}
