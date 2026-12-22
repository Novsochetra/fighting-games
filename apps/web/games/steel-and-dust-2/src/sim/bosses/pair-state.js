import { activeEnd } from '../../data/moves/define-move.js';
import { heroNear } from '../coop/heroes.js';
import { startMove } from '../fighters/actions.js';

// how long a wave that has gone by the hero is still worth waiting for
const PASSED = 12;

const leadOf = (lion) => lion.lead ?? lion;

export const lionsOf = ({ lead, twin }) => [lead, twin];

export const pairOf = (lion) => leadOf(lion).ai.pair ?? null;

export const isAsleep = (lion) => lion.move?.id === 'lionAsleep';

// it counts as the stone one from the first tick of its turn, before the grey has closed over it
// (stone.js)
export const isTurnedToStone = (lion) =>
  lion.state === 'attack' && ['lionStone', 'lionAsleep'].includes(lion.move?.id);

export const isFree = (lion) =>
  (lion.state === 'idle' || lion.state === 'walk') && !lion.airborne && !lion.frozen;

const THROWN = new Set(['juggle', 'down', 'getup', 'hurt']);

export const isUpset = (lion) =>
  THROWN.has(lion.state) || Boolean(lion.frozen) || Boolean(lion.move?.exposed);

// a move that turns into another counts to its end, as the blow is in the one it turns into
export function isStriking(lion) {
  const { move } = lion;
  if (lion.state !== 'attack' || !move || move.exposed || move.asStone) {
    return false;
  }

  return Boolean(move.then) || lion.moveTime < activeEnd(move);
}

export function waveIsComing(game) {
  return game.projectiles.some(
    (shot) =>
      shot.kind === 'roarWave' &&
      (heroNear(game, shot.x).x - shot.x) * shot.direction > -PASSED * shot.speed,
  );
}

// two heroes may have a lion each; one hero never has two winding up at once
export const sameTarget = (game, lion) => heroNear(game, lion.x) === heroNear(game, lion.twin.x);

export function springTo(game, lion, { move, spot }) {
  lion.ai.spot = spot;
  lion.facing = spot.x >= lion.x ? 1 : -1;
  startMove(game, lion, move);
}
