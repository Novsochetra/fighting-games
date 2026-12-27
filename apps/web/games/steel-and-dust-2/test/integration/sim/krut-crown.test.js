import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { KRUT_KIT } from '../../../src/data/enemies/boss-kits/krut.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { krutArena, playWhile } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';

// how high his crown is over his talons (assets/sprites/enemies/krut.png): lying flat in a swoop or folded
// on a perch, and at the most
const LOWEST = { swoop: 82, perch: 82 };
const TALLEST = 92;
// the lowest row of the health bars, and the row he keeps under where he sits
const BARS = 45;
// between the clock and the score the sky is free to its top
const SKY = { from: 218, to: 303 };
const CLEAR = 55;
// he leaves the screen over its top on purpose in these
const UP_AND_AWAY = new Set(['krutRise', 'krutStoop']);

const originalRandom = Math.random;
const mission = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const { zones } = MISSIONS[mission];
const COURT = { mission, zone: zones.length - 1, left: zones.at(-1).left };
const flights = [
  KRUT_KIT.greeting,
  ...KRUT_KIT.skills.map(({ move }) => move),
  KRUT_KIT.ultimate.move,
  KRUT_KIT.phaseTwo.opener,
  'krutLift',
].filter((id) => !UP_AND_AWAY.has(id));

const crownOf = ({ x, y, move }) => ({
  row: y - (LOWEST[move.strip] ?? TALLEST),
  sits: move.strip === 'perch',
  at: x - COURT.left,
});

const inOpenSky = ({ at }) => at > SKY.from && at < SKY.to;

const isOutOfSight = ({ x }) => x > COURT.left + VIEW_WIDTH + 60;

// the rows of his crown through a move and those it goes on into, on his own court
function rowsOf(id, hero) {
  const arena = krutArena({ ...COURT, hero });
  const { game, krut } = arena;
  game.player.invincible = 9999;
  startMove(game, krut, id);

  const rows = [];
  playWhile(arena, () => krut.move, {
    most: 400,
    watch: () => krut.move && !isOutOfSight(krut) && rows.push(crownOf(krut)),
  });

  return rows;
}

const highest = (rows) => Math.min(...rows.map(({ row }) => row));

describe('the crown of Krut', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(flights.flatMap((id) => [60, 330].map((hero) => [id, hero])))(
    'stays under the health bars through %s, a hero at %i',
    (id, hero) => {
      const rows = rowsOf(id, hero);
      const under = id === KRUT_KIT.greeting ? rows.filter((row) => !inOpenSky(row)) : rows;
      expect(under.length ? highest(under) : BARS).toBeGreaterThanOrEqual(BARS);

      const sitting = rows.filter(({ sits }) => sits);
      expect(sitting.length ? highest(sitting) : CLEAR).toBeGreaterThanOrEqual(CLEAR);
    },
  );

  it('stays under them struck again and again out of the air', () => {
    const arena = krutArena({ ...COURT, hero: 200, at: 300 });
    const { game, krut } = arena;
    const rows = [];
    for (let i = 0; i < 40; i++) {
      const move = { damage: 14, knockback: [1, -7], launch: true, hitstop: 0, hitstun: 10 };
      applyHit(game, { attacker: game.player, target: krut, move, x: krut.x, y: krut.y - 40 });
      krut.hp = krut.maxHp;
      playWhile(arena, () => true, { most: 5, watch: () => rows.push({ row: krut.y - TALLEST }) });
    }

    expect(highest(rows)).toBeGreaterThanOrEqual(BARS);
  });

  it('stays under them as he passes over a hero', () => {
    const arena = krutArena({ ...COURT, hero: 200, at: 260 });
    const rows = [];
    arena.game.player.invincible = 9999;
    playWhile(arena, () => true, {
      most: 600,
      watch: () => rows.push({ row: arena.krut.y - TALLEST }),
    });
    expect(highest(rows)).toBeGreaterThanOrEqual(BARS);
  });
});
