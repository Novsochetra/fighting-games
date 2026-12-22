import { FX_COLORS } from '../../art/fx-colors.js';
import { stuffOf, toppleProgress, toppleSpan } from '../../data/topples.js';
import { floorBelow, waterAt } from '../stage/terrain.js';
import { waterLevelAt } from '../stage/water-level.js';
import { burstLeaves } from './canopy-fx.js';
import { burst } from './cloud-burst.js';
import { burstDeadwood, throwSplinter } from './deadwood-fx.js';
import { fxBetween } from './fx-random.js';
import { throwLump } from './rubble.js';

const GRIT_EVERY = 7;
const BRICKS_EVERY = 3;
const LUMPS_EVERY = 5;
const LEAVES_EVERY = 48;
const SPLASH_EVERY = 40;
const ROLL_EVERY = 56;
// its dust and water are already up on the tick it lands, over all it hides as it lies down: so many
// ticks along at the end that struck, and the dust runs back so far a tick
const STRUCK = 8;
const DUST_RUNS = 36;
// what falls on level ground raises its dust off the ground, thinner, as it is fought in
const ON_THE_GROUND = { every: 42, sunk: 1, uneven: 0 };
// it leans this far before it goes over, as its first pictures are painted
const LEAN = 0.2;
// a lion's back, over its feet and from end to end
const BACK_UP = 40;
const BACK_LONG = 44;
const BRICKS_OFF_HIM = 14;

function puff(game, { x, y, count, spread = 6 }) {
  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'dust',
      x: x + fxBetween(game, -spread, spread),
      y: y - 1,
      vx: fxBetween(game, -1.1, 1.1),
      vy: -fxBetween(game, 0.1, 0.8),
      life: 20 + Math.floor(fxBetween(game, 0, 12)),
      maxLife: 32,
      size: 3,
      color: FX_COLORS.brickDust,
    });
  }
}

export function puffShore(game, { x, y }) {
  puff(game, { x, y, count: 8, spread: 9 });
}

function pointOn(topple, up) {
  const angle = LEAN + (Math.PI / 2 - LEAN) * toppleProgress(topple);

  return {
    x: topple.x + topple.direction * Math.sin(angle) * up,
    y: topple.y - Math.cos(angle) * up,
  };
}

export function shedGrit(game, topple) {
  if (topple.time % GRIT_EVERY) {
    return;
  }

  const { x, y } = pointOn(topple, fxBetween(game, 0.2, 0.9) * topple.length);
  const colors = FX_COLORS[stuffOf(topple).debris];
  const vx = fxBetween(game, -0.2, 0.4) * topple.direction;
  const color = colors[Math.floor(fxBetween(game, 0, colors.length))];
  const flight = { bounced: false, resting: false, life: 70, maxLife: 70 };

  game.particles.push({ kind: 'grit', x, y, vx, vy: 0, color, ...flight });
}

export function spitBricks(game, topple) {
  if (topple.time % BRICKS_EVERY) {
    return;
  }

  const { debris, splinters } = stuffOf(topple);
  const throwOff = splinters ? throwSplinter : throwLump;
  const giving = topple.state === 'giving';
  const { x, y } = pointOn(topple, giving ? 4 : fxBetween(game, 0.3, 1) * topple.length);
  const vx = topple.direction * fxBetween(game, -0.6, 1.6);

  throwOff(game, { x, y, vx, vy: giving ? -fxBetween(game, 1, 2.6) : 0, debris });
  if (giving) {
    puff(game, { x: topple.x, y: topple.y, count: 2 });
  }
}

const along = ({ from, to }, every) => {
  const count = Math.max(1, Math.round((to - from) / every));

  return Array.from({ length: count }, (_, i) => from + ((i + 0.5) * (to - from)) / count);
};

// neighbouring splashes are turned apart and start on different ticks, so no two look alike
function burstBelow(game, topple, { x, i }) {
  const level = waterLevelAt(game, x);
  if (level !== null) {
    const direction = i % 2 ? -1 : 1;
    const sprite = stuffOf(topple).splash ?? 'splash';
    burst(game, { sprite, x, y: level, delay: (i % 3) * 3 - STRUCK, direction });
    game.io.sfx('splash', false, { x, vol: 0.5 });
  } else if (!waterAt(game.terrain, x)) {
    puff(game, { x, y: floorBelow(game.terrain, x, topple.y + 1), count: 5, spread: 16 });
  }
}

const tipOf = ({ direction }, { from, to }) => (direction < 0 ? from : to);

// the wall of dust stands behind the fighters, so none is lost in it; only a low roll of it goes over
// their feet
function raiseDust(game, topple, span) {
  const tip = tipOf(topple, span);
  const { every, sunk, uneven } = topple.deck ? stuffOf(topple).dust : ON_THE_GROUND;
  const row = (sprite, { apart, behind, uneven: lift }) =>
    along(span, apart).forEach((x, i) => {
      const delay = Math.round(Math.abs(tip - x) / DUST_RUNS) - STRUCK;
      const y = topple.y + sunk + Math.round(fxBetween(game, 0, lift));
      burst(game, { sprite, x, y, delay, behind, direction: i % 2 ? -1 : 1 });
    });

  row('toppleDust', { apart: every, behind: true, uneven });
  row('toppleRoll', { apart: ROLL_EVERY, behind: false, uneven: 0 });
}

export function breakOver(game, topple, target) {
  const { debris } = stuffOf(topple);
  const y = target.y - BACK_UP;
  for (let i = 0; i < BRICKS_OFF_HIM; i++) {
    const across = (i + 0.5) / BRICKS_OFF_HIM - 0.5;
    const vx = across * 6 + fxBetween(game, -0.5, 0.5);
    const vy = -fxBetween(game, 2.4, 5.2);
    throwLump(game, { x: target.x + across * BACK_LONG, y, vx, vy, debris });
  }

  puff(game, { x: target.x, y, count: 9, spread: BACK_LONG / 2 });
}

function burstBricks(game, topple) {
  const span = toppleSpan(topple);
  raiseDust(game, topple, span);

  const { debris } = stuffOf(topple);
  for (const x of along(span, LUMPS_EVERY)) {
    const vy = -fxBetween(game, 1.4, 4.8);
    throwLump(game, { x, y: topple.y - 2, vx: fxBetween(game, -1.6, 1.6), vy, debris });
  }
}

export function burstLanding(game, topple) {
  (stuffOf(topple).splinters ? burstDeadwood : burstBricks)(game, topple);

  const span = toppleSpan(topple);
  for (const x of along(span, LEAVES_EVERY)) {
    const band = { top: topple.y - 90, bottom: topple.y - 20 };
    burstLeaves(game, { x, colors: FX_COLORS.dryLeaves, band });
  }

  along(span, SPLASH_EVERY).forEach((x, i) => burstBelow(game, topple, { x, i }));
  burst(game, { sprite: 'toppleDoves', x: tipOf(topple, span), y: topple.y - 14, delay: 4 });
}
