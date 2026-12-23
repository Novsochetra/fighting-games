import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_HEIGHT, AP_STONES } from '../../data/ap.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { clamp } from '../../lib/math.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { fxBetween } from '../fx/fx-random.js';
import { addDust } from '../fx/particles.js';
import { floorBelow } from '../stage/terrain.js';
import { flyAt } from './ap-flight.js';
import { preyOf } from './ap-prey.js';
import { loose } from './ap-shot.js';
import { STONE_LANDS, stoneHeight } from './ap-times.js';
import { facePrey } from './ap-turning.js';

const EDGE = 16;
const LOOKS = ['loose', 'corbel', 'lotus'];
const CHIPS = 7;

// each comes up under where her prey stands now, and never where the last one is
function liftStone(game, boss) {
  const { ai } = boss;
  const prey = preyOf(game, boss);
  const { left, right } = screenEdges(game);
  const near = Math.abs(prey.x - ai.lastStone) < AP_STONES.apart;
  const wanted = near ? ai.lastStone + prey.facing * AP_STONES.apart : prey.x;
  const x = Math.round(clamp(wanted, left + EDGE, right - EDGE));
  ai.lastStone = x;

  const y = floorBelow(game.terrain, x, -Infinity);
  ai.lifted = ((ai.lifted ?? -1) + 1) % LOOKS.length;
  const look = LOOKS[ai.lifted];
  loose(game, boss, { kind: 'apStone', x, y, floor: y, look, damage: AP_STONES.damage });
  game.io.sfx('apLift', false, { x });
}

export function playStones(game, boss, move, time) {
  if (time === 0) {
    boss.ai.lastStone = -Infinity;
    flyAt(boss, AP_HEIGHT.stones);
  }

  // once her hair has risen with the stones she keeps her face where it is
  if (time < move.frameAt[1]) {
    facePrey(game, boss);
  }

  if (time % AP_STONES.every === 0 && time < AP_STONES.every * AP_STONES.count) {
    liftStone(game, boss);
  } else if (time === activeEnd(move)) {
    flyAt(boss, AP_HEIGHT.open);
  }
}

function land(game, { x, floor }) {
  shake(game, 3, 9);
  addDust(game, { x, y: floor, count: 8, color: AP_COLORS.stone[1] });
  for (let i = 0; i < CHIPS; i++) {
    game.particles.push({
      kind: 'chunk',
      x: x + fxBetween(game, -9, 9),
      y: floor - fxBetween(game, 2, 14),
      vx: fxBetween(game, -2.2, 2.2),
      vy: fxBetween(game, -3.2, -1),
      life: 48,
      maxLife: 48,
      color: AP_COLORS.stone[i % 3],
    });
  }

  game.io.sfx('break', false, { vol: 0.8, x });
}

// it rises out of the paving in a column of her light, hangs, and falls back onto its own shadow
export function fallStone(game, stone) {
  stone.y = stone.floor - stoneHeight(stone.time);
  if (stone.time === STONE_LANDS) {
    land(game, stone);
  }

  stone.dead = stone.time >= STONE_LANDS + AP_STONES.lies;
}
