import { nudge } from './terrain-motion.js';

// px ahead of him a raider he has pulled in stands, in reach of whatever blow follows
const HELD_AHEAD = 18;
// ticks before his next move by which the chain is in
const IN_EARLY = 2;
// the frame of the chain coming in for a raider at least so many px away
export const CHAIN_REACH = 70;
const FRAMES = [
  [CHAIN_REACH, 9],
  [57, 10],
  [43, 11],
  [31, 12],
  [-Infinity, 13],
];

const isRaider = (target) => target.side === 'enemy' && target.state !== 'ko';

// a boss, or one who wades or floats, is too big to be pulled: the chain takes the hero to him
export const isTooBig = ({ def }) => Boolean(def.boss || def.wades || def.floats);

const gapTo = (fighter, target) => (target.x - fighter.x) * fighter.facing - HELD_AHEAD;

export function chainFrame(away) {
  const [, frame] = FRAMES.find(([least]) => away >= least);

  return ['hook_pull', frame];
}

function reelFrame(fighter) {
  const farthest = Math.max(...fighter.reeled.map((target) => gapTo(fighter, target)));

  return chainFrame(farthest + HELD_AHEAD);
}

// the hook has bitten: everyone on the chain comes in, and `move` is what he does as they arrive
export function startReel(fighter, move) {
  const caught = [...fighter.hitTargets].filter(isRaider);
  if (!caught.length) {
    return;
  }

  Object.assign(fighter, { move, moveTime: 0, hitboxActive: false, reeled: caught });
  fighter.reelFrame = reelFrame(fighter);
  fighter.hitTargets.clear();
}

export function reelIn(game, fighter) {
  const left = Math.max(1, fighter.move.startup - IN_EARLY - fighter.moveTime);
  for (const target of fighter.reeled) {
    const pull = Math.max(0, gapTo(fighter, target)) / left;
    const moved = isTooBig(target) ? fighter : target;
    nudge(game.terrain, moved, moved === fighter ? fighter.facing * pull : -fighter.facing * pull);
    if (moved === target) {
      Object.assign(target, { vx: 0, vy: 0 });
    }
  }

  fighter.reelFrame = reelFrame(fighter);
}
