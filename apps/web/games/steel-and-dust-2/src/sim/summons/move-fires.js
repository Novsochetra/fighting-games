import { FX_SPRITES } from '../../data/fx-sprites.js';
import { bodyPoint } from '../fighters/body-point.js';
import { addBurst } from './bursts.js';

function throwFire(game, fighter, { sprite, ahead, up, scale = 1, follow }) {
  const at = { ahead, up };
  const loop = [0, FX_SPRITES[sprite].frames - 1];
  addBurst(game, {
    sprite,
    scale,
    ...bodyPoint(fighter, at),
    direction: fighter.facing,
    follow: follow && { fighter, at, loop, whileStriking: true },
  });
}

// the flames a move names in `fires`: each once as it strikes, or again `every` few ticks while it
// goes on striking; one with `follow` stays on his foot until the strike is over
export function throwMoveFires(game, fighter, move, time) {
  const since = time - move.startup;
  for (const fire of move.fires ?? []) {
    if (since === 0 || (fire.every && since % fire.every === 0)) {
      throwFire(game, fighter, fire);
    }
  }
}

export function burstOnBlow(game, { move, x, y }) {
  if (move.blow) {
    addBurst(game, { sprite: 'breakspinBlow', x, y, scale: move.blow });
  }
}
