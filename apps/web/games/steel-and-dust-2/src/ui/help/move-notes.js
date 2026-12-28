import { MOVE_TAGS } from '../../data/move-list.js';

export function damageOf(move) {
  const hits = move.multiHit ? Math.ceil(move.active / move.multiHit) : 1;

  return hits > 1 ? `${move.damage}×${hits}` : `${move.damage}`;
}

export function tagsOf(move) {
  const labels = MOVE_TAGS.filter(([property]) => move[property]).map(([, label]) => label);

  return labels.join(' · ') || 'A plain hit.';
}
