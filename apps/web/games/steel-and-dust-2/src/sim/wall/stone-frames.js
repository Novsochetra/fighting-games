import { partAt } from '../../data/wall-soldiers.js';
import { strideFrame } from './stride.js';

// frames of a soldier's own strips on his way out of the wall and back (enemy-sprites.js)
const OUT = { half: 0, whole: 1, lean: 2, step: 3, land: 4, rise: 5 };
const GETUP = [8, 7, 6, 5];
const BACK = [2, 1, 0];

const along = (frames, share) =>
  frames[Math.min(frames.length - 1, Math.floor(share * frames.length))];

const HOME = {
  reel: () => ['hurt', 1],
  lie: (_part, { airborne }) => (airborne ? null : ['ko', 8]),
  up: ({ share }) => ['ko', along(GETUP, share)],
  kneel: ({ share }) => ['kneel', along([0, 1], share)],
  bow: ({ share }) => ['kneel', along([1, 2, 3, 3, 3], share)],
  light: () => ['kneel', 3],
  lower: ({ share }) => ['wake', share < 0.3 ? 5 : 1],
  climb: () => ['wake', 3],
  back: ({ share }) => ['wake', along(BACK, share)],
};

export function partOf({ inStone, goingHome }) {
  if (goingHome) {
    return partAt(goingHome.parts, Math.max(0, goingHome.time - 1));
  }

  return inStone ? partAt(inStone.parts, Math.max(0, inStone.time - 1)) : null;
}

const IN_WALL = new Set(['seam', 'half', 'whole', 'lean', 'back']);

export const isPartOfWall = (fighter) => IN_WALL.has(partOf(fighter)?.name);

// [strip, frame] on his way out or home; null where nothing of him is to be seen, or on any other day
export function stoneFrame(fighter) {
  const part = partOf(fighter);
  if (!part) {
    return null;
  }

  if (part.name in OUT) {
    return ['wake', OUT[part.name]];
  }

  return HOME[part.name]?.(part, fighter) ?? null;
}

function walkOrFall(fighter, sprite) {
  return partOf(fighter)?.name === 'walk' ? strideFrame(fighter, sprite) : null;
}

export function ownFrame(fighter, sprite) {
  if (fighter.goingHome || fighter.inStone) {
    return stoneFrame(fighter) ?? walkOrFall(fighter, sprite);
  }

  return fighter.def?.shieldRest && sprite.strips.block && fighter.blockFlash > 0
    ? ['block', fighter.blockFlash > 7 ? 1 : 0]
    : null;
}
