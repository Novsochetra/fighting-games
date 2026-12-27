import { FX_COLORS } from '../../art/fx-colors.js';
import { THOUSAND_CUTS } from '../../data/ultimates/thousand-cuts.js';
import { addSparks } from '../fx/particles.js';
import { addBurst } from './bursts.js';

const { fadeAfter } = THOUSAND_CUTS;
// a copy nothing calls on goes out after this long
const COPY_LIFE = 600;
const BODY_MIDDLE = 22;

// the hero's own shape in light where he stopped after a cut, holding the follow-through of `sprite`
// ([strip, strike frame]) until the ultimate calls on it to swing
export function leaveLightCopy(game, { x, y, facing, sprite, hero }) {
  game.summons.push({
    kind: 'lightCopy',
    hero,
    x,
    y,
    direction: facing,
    sprite,
    side: 'player',
    time: 0,
    swungAt: null,
  });
}

// it swings its cut once more, with him, and goes out a beat later
export function swingLightCopy(copy) {
  copy.swungAt = copy.time;
}

const goesOutAt = ({ swungAt }) => (swungAt === null ? COPY_LIFE : swungAt + fadeAfter);

export function updateLightCopy(game, copy) {
  if (copy.time < goesOutAt(copy)) {
    return;
  }

  const y = copy.y - BODY_MIDDLE;
  addBurst(game, { sprite: 'angkorBlast', x: copy.x, y });
  addSparks(game, { x: copy.x, y, count: 6, color: FX_COLORS.reliefRim, speed: 2 });
  copy.done = true;
}
