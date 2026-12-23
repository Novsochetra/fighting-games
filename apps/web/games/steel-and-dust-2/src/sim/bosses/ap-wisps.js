import { AP_HEIGHT, AP_POINTS, AP_WISPS } from '../../data/ap.js';
import { bodyPoint } from '../fighters/body-point.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { floorBelow } from '../stage/terrain.js';
import { flyAt } from './ap-flight.js';
import { preyOf } from './ap-prey.js';
import { loose } from './ap-shot.js';
import { wispAt } from './ap-times.js';
import { facePrey } from './ap-turning.js';

const EDGE = 8;
const FAN = [-1, 0, 1];
// they come down on the floor the hero stands on, whether over a ledge or under it
const OVER_FEET = 24;

function spit(game, boss) {
  const from = bodyPoint(boss, AP_POINTS.mouth);
  const prey = preyOf(game, boss);
  const { left, right } = screenEdges(game);
  const spots = FAN.map((place) => prey.x + place * AP_WISPS.gap).filter(
    (x) => x > left + EDGE && x < right - EDGE,
  );

  for (const x of spots) {
    const y = floorBelow(game.terrain, x, prey.y - OVER_FEET);
    loose(game, boss, { kind: 'apWisp', ...from, from, to: { x, y }, damage: AP_WISPS.damage });
  }

  game.io.sfx('apWisp', false, { x: boss.x, dir: boss.facing });
}

export function playWisps(game, boss, move, time) {
  if (time === 0) {
    flyAt(boss, AP_HEIGHT.wisps);
    game.io.sfx('apGasp', false, { x: boss.x });
  }

  if (time < move.startup) {
    facePrey(game, boss);
  } else if (time === move.startup) {
    spit(game, boss);
  } else if (time === move.startup + move.active) {
    flyAt(boss, AP_HEIGHT.open);
  }
}

export function flyWisp(game, wisp) {
  Object.assign(wisp, wispAt(wisp, wisp.time));
  if (wisp.time >= AP_WISPS.flight) {
    wisp.dead = true;
    burstWisp(game, wisp, wisp.to);
  }
}

function burstWisp(game, wisp, { x, y }) {
  game.projectiles.push({
    ...wisp,
    kind: 'apBurst',
    x,
    y,
    time: 0,
    dead: false,
    hitTargets: new Set(),
  });
  game.io.sfx('apBurst', false, { vol: 0.7, x });
}
