import { MOVE_INPUTS, MOVE_TAGS } from '../../data/move-list.js';
import { ultimateOf } from '../../data/ultimates/index.js';
import { inputLabel } from './key-label.js';

const tagHtml = (label) => `<span class="tag-l">${label}</span>`;

const ULTIMATE_TAGS = tagHtml('Ultimate') + tagHtml('Invincible');

function damageOf(move) {
  const hits = move.multiHit ? Math.ceil(move.active / move.multiHit) : 1;

  return hits > 1 ? `${move.damage}×${hits}` : move.damage;
}

export function moveNotes(id, move, touch) {
  const tags = MOVE_TAGS.filter(([property]) => move[property])
    .map(([, label]) => tagHtml(label))
    .join('');

  return {
    input: inputLabel(MOVE_INPUTS[id], touch),
    name: move.name,
    damage: damageOf(move),
    tags,
  };
}

export function ultimateNotes(heroId, touch) {
  const { name, damageText } = ultimateOf(heroId);

  return {
    input: `${inputLabel('L', touch)} (full bar)`,
    name,
    damage: damageText,
    tags: ULTIMATE_TAGS,
  };
}
