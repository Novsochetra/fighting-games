import { COLORS } from '../../art/colors.js';
import { SHARD_COLORS } from '../../art/shard-colors.js';
import { randomBetween } from '../../lib/math.js';
import { crateBox, overlaps } from '../combat/boxes.js';
import { shake } from '../fx/camera-fx.js';
import { breaksInPieces, throwPieces } from '../fx/goods-pieces.js';

const CRATE = { ware: 'wood', above: 10 };
// the bowl of rice before the great face: few and small shards that never fall past its stone, for sparrows sit on the wall below
const RICE_BOWL = { ware: 'clay', above: 6, shapes: [1, 2, 2, 1, 2], grain: 'rice', brief: true };

export function createCrates(crates) {
  return crates.map((crate) => ({
    x: crate.x,
    y: crate.y,
    item: crate.item,
    broken: false,
    hit: 0,
    ...(crate.low && { low: true }),
    ...(crate.kind && { kind: crate.kind }),
  }));
}

function scatterBoards(game, crate) {
  if (breaksInPieces(game)) {
    const { above, ...pieces } = crate.low ? RICE_BOWL : CRATE;
    throwPieces(game, { ...pieces, x: crate.x, y: crate.y - above, floor: crate.y });

    return;
  }

  const [light, dark] = SHARD_COLORS[crate.kind] ?? [COLORS.crateWood, COLORS.crateDark];
  for (let i = 0; i < 14; i++) {
    game.particles.push({
      kind: 'chunk',
      x: crate.x + randomBetween(-6, 6),
      y: crate.y - 8 + randomBetween(-5, 5),
      vx: randomBetween(-2.2, 2.2),
      vy: randomBetween(-3.6, -1),
      life: 60,
      maxLife: 60,
      color: i % 3 ? light : dark,
    });
  }
}

export function breakCrate(game, crate) {
  crate.broken = true;
  game.score += 50;
  game.io.sfx('break');
  shake(game, 1, 4);
  scatterBoards(game, crate);

  game.pickups.push({
    x: crate.x,
    y: crate.y - 12,
    vy: -2.6,
    item: crate.item,
    time: 0,
    landed: false,
  });
}

export function breakCratesIn(game, area) {
  for (const crate of game.crates) {
    if (!crate.broken && overlaps(area, crateBox(crate))) {
      breakCrate(game, crate);
    }
  }
}
