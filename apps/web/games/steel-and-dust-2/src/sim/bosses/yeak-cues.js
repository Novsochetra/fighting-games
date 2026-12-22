import { FX_COLORS } from '../../art/fx-colors.js';
import { stoneInWay } from '../combat/shelter.js';
import { bodyPoint, bodySize } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { floodSplash } from '../fx/flood-fx.js';
import { addDust } from '../fx/particles.js';
import { startFloodDrift } from '../hazards/flood-drift.js';
import { landClub } from '../hazards/flood-waves.js';
import { markSpouts } from '../hazards/spouts.js';
import { lobStepBlock } from '../hazards/step-blocks.js';
import { addBurst } from '../summons/bursts.js';
import { WADE_CUES } from './wade-between.js';

// where his club's head and his flanks are, in his own units
const CLUB = { ahead: 48 };
const FLANKS = [-22, 20];

export const holdsClubHigh = (move, time) =>
  Boolean(move?.drips?.some(([from, until]) => time >= from && time < until));

function roar(game, boss) {
  game.io.sfx('roar', false, { x: boss.x });
  shake(game, 4, 24);
}

function cutAir(game, boss, { cuts }) {
  addBurst(game, {
    sprite: cuts.sprite,
    ...bodyPoint(boss, cuts),
    scale: bodySize(boss, 1),
    direction: boss.facing,
  });
}

const canClang = (move) => Boolean(move.sheltered && move.hitbox);

// the red lane of a sweep ends where a stone will stop the club, so the lee is there to see
function markLee(game, boss, move) {
  const [ahead, , width] = move.hitbox;
  const reach = (ahead + width) * boss.scale;
  const stone = stoneInWay(game.terrain, boss, reach);
  boss.laneEnd = stone ? Math.abs(stone.x - boss.x) : reach;
  boss.stone = stone;
}

function clangOnStone(game, boss) {
  if (!boss.stone) {
    return;
  }

  const { x, top } = boss.stone;
  addDust(game, { x, y: top + 6, count: 10, color: FX_COLORS.gravel });
  shake(game, 3, 8);
  game.io.sfx('break', false, { x });
}

function stamp(game, boss, { stamps }) {
  shake(game, 4, 14);
  game.io.sfx('heavy', false, { x: boss.x });
  FLANKS.forEach((ahead) => floodSplash(game, bodyPoint(boss, { ahead }), { vol: 0.7 }));
  markSpouts(game, boss, stamps);
}

function strikeFlood(game, boss) {
  floodSplash(game, bodyPoint(boss, CLUB));
  floodSplash(game, bodyPoint(boss, { ahead: CLUB.ahead - 14 }), { vol: 0.5 });
  shake(game, 6, 26);
  game.io.sfx('boom', false, { x: boss.x });
  startFloodDrift(game);
}

export const YEAK_CUES = [
  [(move, time) => time === move.roarsAt, roar],
  [(move, time) => time === move.cuts?.at, cutAir],
  [
    holdsClubHigh,
    (_game, boss) => Object.assign(boss, { dripping: Math.max(boss.dripping ?? 0, 24) }),
  ],
  [(move, time) => canClang(move) && time <= move.startup, markLee],
  [(move, time) => canClang(move) && time === move.startup + 2, clangOnStone],
  [(move, time) => Boolean(move.clubLands?.at.includes(time)), landClub],
  [(move, time) => time === move.stamps?.at, stamp],
  [(move, time) => Boolean(move.lobs) && time === move.startup, lobStepBlock],
  [(move, time) => time === move.strikesFlood, strikeFlood],
  ...WADE_CUES,
];
