import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { isUnnamed } from '../../../src/sim/bosses/false-naga-rise.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { runTicks } from '../../support/test-game.js';
import { atTheIsland } from '../../support/false-naga-game.js';

function watchIt() {
  const { game, boss, heard } = atTheIsland();
  const seen = [];
  while (boss.surfacing > 0) {
    runTicks(game, 1);
    seen.push({
      frame: enemyAnimation(boss, ENEMY_SPRITES.falseNaga).join(' '),
      sunk: boss.pool.sunk,
      isNamed: !isUnnamed(boss),
      banner: game.banner?.text,
      hood: heard.includes('falseNagaOpens'),
    });
  }

  return { seen, heard };
}

describe('the False Naga as it wakes', () => {
  it('comes up dark and shut, burns, opens blade by blade, and only then is it named', () => {
    const { seen } = watchIt();
    const up = seen.filter(({ sunk }) => sunk < 90);
    const order = [...new Set(up.map(({ frame }) => frame))];

    expect(order.slice(0, 6)).toEqual(['rise 0', 'rise 1', 'rise 2', 'rise 3', 'rise 4', 'call 1']);
    expect(seen.find(({ isNamed }) => isNamed).hood).toBe(true);
    expect(seen.filter(({ banner }) => banner === 'False Naga').every((one) => one.isNamed)).toBe(
      true,
    );
  });

  it('stands still with its eye burning before its hood opens', () => {
    const { seen } = watchIt();
    const waits = seen.filter(({ frame, sunk }) => frame === 'rise 1' && sunk === 0);

    expect(waits.length).toBeGreaterThan(15);
  });

  it('is heard at each step of it', () => {
    const { heard } = watchIt();
    const steps = ['falseNagaRises', 'falseNagaWakes', 'falseNagaOpens'];

    expect(steps.map((key) => heard.indexOf(key))).toEqual(
      steps.map((key) => heard.indexOf(key)).toSorted((first, second) => first - second),
    );
    expect(steps.every((key) => heard.includes(key))).toBe(true);
  });
});
