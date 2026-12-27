import { LAKE_COLORS } from '../../art/lake-colors.js';
import { breakableLook } from '../../data/breakable-looks.js';
import { wareOf } from '../../data/goods-pieces.js';
import { BREAKABLE, BREAKABLE_KINDS } from '../../data/lake-hazards.js';
import { LAKE_PROP_SETS } from '../../data/lake-prop-sets.js';
import { randomBetween } from '../../lib/math.js';
import { overlaps } from '../combat/boxes.js';
import { shake } from '../fx/camera-fx.js';
import { breaksInPieces, throwPieces } from '../fx/goods-pieces.js';
import { spillPieces } from '../items/loot-pieces.js';
import { missionOf } from '../stage/mission.js';

const SHARD_COLORS = {
  jar: [LAKE_COLORS.clay, LAKE_COLORS.clayDark],
  rainJar: [LAKE_COLORS.clay, LAKE_COLORS.clayDark],
  finial: [LAKE_COLORS.stone, LAKE_COLORS.stoneDark],
  crate: [LAKE_COLORS.plank, LAKE_COLORS.stakeDark],
  openCrate: [LAKE_COLORS.plank, LAKE_COLORS.stakeDark],
  basket: [LAKE_COLORS.wicker, LAKE_COLORS.stakeDark],
  fishTraps: [LAKE_COLORS.wicker, LAKE_COLORS.stakeDark],
  jarRack: [LAKE_COLORS.clay, LAKE_COLORS.stakeDark],
  toolRack: [LAKE_COLORS.wicker, LAKE_COLORS.stakeDark],
  trough: [LAKE_COLORS.clay, LAKE_COLORS.clayDark],
  wedges: [LAKE_COLORS.clay, LAKE_COLORS.stakeDark],
  charcoal: [LAKE_COLORS.wicker, LAKE_COLORS.stakeDark],
  bowlCrates: [LAKE_COLORS.plank, LAKE_COLORS.stakeDark],
  raftCrate: [LAKE_COLORS.plank, LAKE_COLORS.stakeDark],
  barrel: [LAKE_COLORS.stake, LAKE_COLORS.stakeDark],
  sack: [LAKE_COLORS.wicker, LAKE_COLORS.plank],
  riceSacks: [LAKE_COLORS.wicker, LAKE_COLORS.plank],
  riceRail: [LAKE_COLORS.wicker, LAKE_COLORS.stakeDark],
  seedBaskets: [LAKE_COLORS.wicker, LAKE_COLORS.plank],
  sackBasket: [LAKE_COLORS.wicker, LAKE_COLORS.plank],
  pot: [LAKE_COLORS.clay, LAKE_COLORS.clayDark],
  gourds: [LAKE_COLORS.wicker, LAKE_COLORS.stakeDark],
};

export function createBreakables(breakables = []) {
  return breakables.map((thing) => ({
    ...thing,
    hits: 0,
    broken: false,
    cooldown: 0,
    shake: 0,
  }));
}

export function breakableBox({ x, y, kind }) {
  const { halfWidth, height } = BREAKABLE_KINDS[kind];

  return { x: x - halfWidth, y: y - height, width: halfWidth * 2, height };
}

function scatterShards(game, thing) {
  const colors = SHARD_COLORS[thing.kind];
  for (let i = 0; i < 12; i++) {
    game.particles.push({
      kind: 'chunk',
      x: thing.x + randomBetween(-6, 6),
      y: thing.y - 10 + randomBetween(-5, 5),
      vx: randomBetween(-2.4, 2.4),
      vy: randomBetween(-3.8, -1.2),
      life: 55,
      maxLife: 55,
      color: colors[i % 2],
    });
  }
}

function breakOwnWare(game, thing) {
  const { wholes } = LAKE_PROP_SETS[missionOf(game).lakeProps];
  const { whole } = breakableLook(thing, game.breakables.indexOf(thing), wholes);
  throwPieces(game, { ware: wareOf(whole), x: thing.x, y: thing.y - 11, floor: thing.y });
}

function smash(game, thing) {
  const { loot, height } = BREAKABLE_KINDS[thing.kind];

  thing.broken = true;
  game.score += BREAKABLE.score;
  if (breaksInPieces(game)) {
    breakOwnWare(game, thing);
  } else {
    scatterShards(game, thing);
  }

  spillPieces(game, { kinds: loot, x: thing.x, y: thing.y - height / 2, spread: 1.2 });
  shake(game, 1, 4);
  game.io.sfx('break', false, { x: thing.x });
}

export function strikeBreakable(game, thing) {
  if (thing.broken || thing.cooldown > 0) {
    return;
  }

  Object.assign(thing, {
    hits: thing.hits + 1,
    cooldown: BREAKABLE.cooldown,
    shake: BREAKABLE.shake,
  });
  if (thing.hits >= BREAKABLE_KINDS[thing.kind].hits) {
    smash(game, thing);
  } else {
    game.io.sfx('blunt', false, { x: thing.x });
  }
}

export function breakablesIn(game, area) {
  return game.breakables.filter((thing) => !thing.broken && overlaps(area, breakableBox(thing)));
}

export function updateBreakables(game) {
  for (const thing of game.breakables) {
    thing.cooldown = Math.max(0, thing.cooldown - 1);
    thing.shake = Math.max(0, thing.shake - 1);
  }
}
