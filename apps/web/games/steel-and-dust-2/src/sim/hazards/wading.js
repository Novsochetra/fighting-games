import { VIEW_WIDTH } from '../../config.js';
import { isPlayer } from '../fighters/loadout.js';
import { addSeaSpray } from '../fx/sea-spray.js';
import { waterRound } from '../stage/waded-water.js';

// how long a ring runs out over the water, and how many lie on it at once
export const RING_TICKS = 38;
const MOST_RINGS = 40;
const ON_FOOT = new Set(['idle', 'walk', 'run']);
const STILL_EVERY = 52;
const DASH_EVERY = 4;

export const createWading = (shallows = []) => ({
  spans: shallows.filter(({ wade }) => wade),
  rings: [],
});

const isOver = (spans, { x, airborne }) =>
  airborne && spans.some(({ from, to }) => x >= from && x < to);

function spreadRing(game, x, { wading, size = 1 }) {
  const { rings } = game.wading;
  rings.push({ x, y: wading.level, water: wading.water, size, time: 0 });
  rings.splice(0, rings.length - MOST_RINGS);
}

const inEarshot = (game, x) => x > game.camera.x - 20 && x < game.camera.x + VIEW_WIDTH + 20;

export function wadeStep(game, fighter) {
  const { x, facing, wading } = fighter;
  spreadRing(game, x + facing * 4, { wading });
  addSeaSpray(game, { x: x + facing * 5, y: wading.level, count: 2, direction: facing });

  if (isPlayer(fighter) && inEarshot(game, x)) {
    game.io.sfx('wetStep', false, { x });
  }
}

function comeDown(game, { x, wading }) {
  spreadRing(game, x, { wading, size: 2 });
  addSeaSpray(game, { x, y: wading.level, count: 7 });
  if (inEarshot(game, x)) {
    game.io.sfx('wetLand', false, { x });
  }
}

function stir(game, fighter) {
  const { state, stateTime, animTime, x, wading } = fighter;
  if (state === 'dash' && stateTime % DASH_EVERY === 0) {
    wadeStep(game, fighter);
  } else if (state === 'idle' && animTime % STILL_EVERY === 0) {
    spreadRing(game, x, { wading });
  }
}

// only a walk is held back, and only the step taken this tick; one frozen in a hit took none
function slow(fighter) {
  if (ON_FOOT.has(fighter.state) && fighter.hitstop === 0) {
    fighter.x -= fighter.vx * (1 - fighter.wading.wade);
  }
}

function wadeOn(game, fighter) {
  const { spans } = game.wading;
  const fell = fighter.overWater;
  fighter.wading = fighter.removed ? null : waterRound(spans, fighter);
  fighter.overWater = isOver(spans, fighter);

  if (!fighter.wading) {
    return;
  }

  if (fell) {
    comeDown(game, fighter);
  }

  slow(fighter);
  stir(game, fighter);
}

export function updateWading(game) {
  const { wading } = game;
  if (!wading.spans.length) {
    return;
  }

  for (const fighter of game.fighters) {
    wadeOn(game, fighter);
  }

  for (const ring of wading.rings) {
    ring.time++;
  }

  wading.rings = wading.rings.filter(({ time }) => time < RING_TICKS);
}
