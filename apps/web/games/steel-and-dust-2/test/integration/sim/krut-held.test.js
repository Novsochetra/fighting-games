import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { missionAt } from '../../../src/data/missions/index.js';
import { bossHpOn } from '../../../src/data/boss-toughness.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { startCoop } from '../../../src/sim/coop/partner.js';
import { selectMission } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { igniteTarget } from '../../../src/sim/summons/burn.js';
import { COURT, inHisCourt } from '../../support/garuda-court.js';
import { hasOpened, krutArena } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const BLOW = { damage: 60, knockback: [1, 0], hitstop: 0, hitstun: 4 };

function strike({ game, krut }, times = 20) {
  for (let i = 0; i < times; i++) {
    applyHit(game, { attacker: game.player, target: krut, move: BLOW, x: krut.x, y: krut.y - 30 });
  }

  return krut.hp / krut.maxHp;
}

const shows = ({ krut }, id) => {
  krut.ai.kit.shownAt = { ...krut.ai.kit.shownAt, [id]: 0 };
};

function metBy(partner) {
  const game = createPlayingGame();
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, COURT.mission);
  spawnEnemy(game, 'krut', 1);

  return game.boss.maxHp;
}

describe('Krut worn down too fast', () => {
  beforeEach(() => {
    Math.random = seededRandom(31);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  // two heroes beat him in 18 seconds, before his great storm had ever come
  it('is held at 40% until the dust has come once, and at 15% until the Storm of Feathers has', () => {
    const arena = inHisCourt();
    hasOpened(arena.krut);
    expect(strike(arena)).toBeCloseTo(0.4, 2);

    shows(arena, 'krutIntoStorm');
    expect(strike(arena)).toBeCloseTo(0.15, 2);

    shows(arena, 'krutTempest');
    expect(strike(arena)).toBe(0);
    expect(arena.game.boss.state).toBe('ko');
  });

  it('is held by no fire either', () => {
    const { game, krut } = inHisCourt();
    Object.assign(krut, { hp: krut.maxHp * 0.4, state: 'hurt', stateTime: 9999 });
    igniteTarget(game, krut, 200);
    runTicks(game, 200);

    expect(krut.hp).toBeGreaterThanOrEqual(krut.maxHp * 0.4);
  });

  it('is held on his own road alone, as his Storm of Feathers comes on no other', () => {
    expect(strike(krutArena())).toBe(0);
  });

  it('shows the dust and then his great storm as soon as he can', () => {
    const { game, krut } = inHisCourt();
    hasOpened(krut);
    krut.hp = krut.maxHp * 0.15;
    krut.ai.cooldown = 0;
    game.player.maxHp = game.player.hp = 9999;
    const seen = new Set();
    for (let i = 0; i < 1600 && !seen.has('krutTempest'); i++) {
      runTicks(game, 1);
      seen.add(krut.move?.id);
    }

    expect([...seen]).toEqual(expect.arrayContaining(['krutIntoStorm', 'krutTempest']));
    expect(krut.ai.kit.shownAt.krutTempest).toBeGreaterThan(0);
  });

  // held there till he had shown his other skills, he took 20 seconds of blows for nothing
  it('goes into the dust at once from the share he is held at, whatever he has not shown yet', () => {
    const { game, krut } = inHisCourt();
    krut.hp = krut.maxHp * 0.4;
    krut.ai.cooldown = 0;
    runTicks(game, 2);

    expect(krut.move?.id).toBe('krutIntoStorm');
  });

  it('has more health against two heroes', () => {
    const alone = bossHpOn(missionAt(COURT.mission).slot, ENEMY_TYPES.krut.hp);
    expect(metBy(null)).toBe(alone);
    expect(metBy('ember') / alone).toBeCloseTo(1.6, 2);
  });
});
