import { FX_COLORS } from '../../art/fx-colors.js';
import { RUN_STRIDE_TICKS } from '../hero-animation.js';
import { currentZone } from '../stage/mission.js';
import { kickLeaves } from './canopy-fx.js';
import { addLyingDust } from './lying-dust.js';
import { addDust, isInWater } from './particles.js';
import { ownFeet } from './soil.js';

// after so many strides a run raises no more than specks
const SET_OFF = 2 * RUN_STRIDE_TICKS;
const LEAVES = 2;

function ownDust(game, { x, y }) {
  const own = game.stage && ownFeet(game);

  return own && !isInWater(game, { x, y }) ? own : null;
}

function throwLeaves(game, { x, y }) {
  const { litter, left } = currentZone(game);
  if (litter?.some(([from, to]) => x > left + from && x < left + to)) {
    for (let i = 0; i < LEAVES; i++) {
      kickLeaves(game, { x: x + 8 * (i ? 1 : -1), y, colors: FX_COLORS.dryLeaves });
    }
  }
}

export function landingDust(game, { x, floor }) {
  const own = ownDust(game, { x, y: floor });
  if (own) {
    addLyingDust(game, { sprite: own.lands, x, y: floor });
  } else {
    addDust(game, { x, y: floor, count: 3 });
  }
}

export function fallingDust(game, { x, floor, count }) {
  const own = ownDust(game, { x, y: floor });
  if (own) {
    addLyingDust(game, { sprite: own.falls, x, y: floor });
    throwLeaves(game, { x, y: floor });
  } else {
    addDust(game, { x, y: floor, count });
  }
}

// behind the heel of one who sets off (`ran`, ticks since), dashes or skids; `way` he goes, `back` the px his heel is behind
export function heelDust(game, { x, y, way, count, ran = 0, back = 0 }) {
  const own = ran < SET_OFF && ownDust(game, { x, y });
  if (own) {
    const sprite = `${own.runs}${way < 0 ? 'Left' : ''}`;
    addLyingDust(game, { sprite, x: x - way * back, y, behind: true });
  } else {
    addDust(game, { x: x - way * back, y, count });
  }
}
