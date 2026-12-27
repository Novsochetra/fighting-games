import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { rockScale, sheetOf } from '../../data/fx-sprites.js';
import { clamp } from '../../lib/math.js';
import { drawFxFrame, drawFxLoop, fxFrameAt } from './fx-sheets.js';
import { drawLandingMark } from './landing-mark.js';
import { drawRockTrail } from './rock-trail.js';
import { drawSeaSpout } from './sea-spout.js';

const SHARD_BOUNCE = [0, 1, 2, 3, 2, 1];
// a stone drawn from the road's own strips (`rockLook` on its mission, fx-sprites-road-shots.js)
const ROAD_LOOK = 'pk';

// the spot a boulder will land on is marked like every boss danger, a blinking red bar on the
// ground as wide as the boulder, under a shadow that grows and darkens as it comes down
export function drawLandingShadow(painter, rock) {
  const fall = rock.floor - rock.y;
  const half = Math.round(clamp(16 - fall / 16, 6, 14) * (rock.size ?? 1));
  painter.alpha((rock.time >> 2) & 1 ? 0.65 : 0.4).use(COLORS.red);
  painter.rect(rock.x - half, rock.floor - 1, half * 2, 6);
  painter.use(FX_COLORS.dangerLight).rect(rock.x - half, rock.floor - 1, half * 2, 1);
  painter.alpha(clamp(0.75 - fall / 500, 0.4, 0.65)).use(COLORS.outline);
  painter.rect(rock.x - half, rock.floor - 1, half * 2, 2);
  painter.rect(rock.x - half + 2, rock.floor - 2, half * 2 - 4, 1);
  painter.alpha(1);
}

const RUST = [FX_COLORS.rockDark, FX_COLORS.rock, FX_COLORS.rockLight];
const STONE = [FX_COLORS.greyStoneDark, FX_COLORS.greyStone, FX_COLORS.greyStoneLight];

// the road's own mark lies under the fighters' feet, the older one over them
export function drawRoadMark(painter, rock, sheets, road) {
  if (rock.look === ROAD_LOOK) {
    drawLandingMark(painter, rock, sheets, road);
  }
}

function drawTumbling(painter, sheets, { rock, name, scale }) {
  const { x, y, time, direction } = rock;
  drawFxLoop(painter, sheets, { name, time, x, y, scale, facing: direction });
}

export function drawBoulder(painter, rock, sheets) {
  if (rock.look === ROAD_LOOK) {
    drawRockTrail(painter, rock);
  } else {
    drawLandingShadow(painter, rock);
  }

  const [name, scale] = [sheetOf(rock, 'boulder'), rockScale(rock, 'boulder')];
  drawTumbling(painter, sheets, { rock, name, scale });
}

// a thrown brick is as big as the one in the Brick Hod's hand
export function drawBrick(painter, brick, sheets) {
  drawLandingShadow(painter, brick);
  drawTumbling(painter, sheets, { rock: brick, name: 'brick', scale: 1 });
}

export function drawFigFruit(painter, fig, sheets) {
  drawLandingShadow(painter, fig);
  drawTumbling(painter, sheets, { rock: fig, name: 'figFruit', scale: 1 });
}

function drawRoadShard(painter, { x, y, time, direction }, sheets) {
  const bounce = SHARD_BOUNCE[time % SHARD_BOUNCE.length];
  drawFxLoop(painter, sheets, { name: 'pkShard', time, x, y: y - bounce, facing: direction });
}

export function drawShard(painter, shard, sheets) {
  if (shard.look === ROAD_LOOK) {
    drawRoadShard(painter, shard, sheets);
    return;
  }

  const y = Math.round(shard.y - 3 - SHARD_BOUNCE[shard.time % SHARD_BOUNCE.length]);
  const [dark, rock, light] = shard.look === 'stone' ? STONE : RUST;
  painter.use(dark).rect(shard.x - 2, y - 1, 4, 4);
  painter.use(rock).rect(shard.x - 1, y, 2, 2);
  painter.use(light).rect(shard.x - 1, y, 1, 1);
}

// before it bursts up, a spike shows as a crack widening in the road
function drawCrack(painter, spike) {
  const width = Math.round(clamp(3 + (30 + spike.time) / 3, 3, 12));
  painter.use(FX_COLORS.crack).rect(spike.x - width / 2, spike.y - 1, width, 1);
  painter.rect(spike.x - 1, spike.y - 2, 2, 1);
}

// a toppled stalk lies where it fell, then fades
export function drawBamboo(painter, stalk, sheets) {
  const frame = Math.min(3, Math.floor(stalk.time / 6));
  painter.alpha(clamp((70 - stalk.time) / 12, 0, 1));
  drawFxFrame(painter, sheets, {
    name: 'bamboo',
    frame,
    x: stalk.x,
    y: stalk.y,
    facing: stalk.direction,
  });
  painter.alpha(1);
}

export function drawSpike(painter, spike, sheets) {
  if (spike.time < 0) {
    drawCrack(painter, spike);
    return;
  }

  if (spike.style === 'sea') {
    drawSeaSpout(painter, spike);
    return;
  }

  const frame = fxFrameAt('spike', spike.time);
  drawFxFrame(painter, sheets, {
    name: 'spike',
    frame,
    x: spike.x,
    y: spike.y,
    facing: spike.direction,
  });
}
