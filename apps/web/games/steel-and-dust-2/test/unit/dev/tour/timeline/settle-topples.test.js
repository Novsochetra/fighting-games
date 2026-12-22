import { afterEach, describe, expect, it } from 'vitest';

import { seekTo } from '../../../../../dev/tour/src/timeline/seek.js';
import { settleTopples } from '../../../../../dev/tour/src/timeline/settle-topples.js';
import { missionAt } from '../../../../../src/data/missions/index.js';
import { TOWER, toppleGame } from '../../../../support/topple-game.js';

let road = null;
afterEach(() => road.restore());

describe('the bridges to fell, as the tour seeks along the road', () => {
  it('are down behind the hero, without their dust, and stand again ahead of him', () => {
    road = toppleGame();
    const { game, at } = road;
    seekTo(game, missionAt(0), at(TOWER.at + TOWER.length + 60));

    expect(game.topples[0]).toMatchObject({ state: 'down', landedAt: null });
    expect(game.terrain.platforms.map(({ kind }) => kind)).toEqual(['spTowerBridge']);
    expect(game.summons).toEqual([]);

    seekTo(game, missionAt(0), at(200));

    expect(game.topples[0].state).toBe('standing');
    expect(game.terrain.platforms).toEqual([]);
  });

  it('leave no bird sitting on what they fell over', () => {
    road = toppleGame();
    const { game, at } = road;
    const under = { x: at(TOWER.at + 40), hider: { tell: { flees: true } }, flushed: null };
    game.covers = [under];
    settleTopples(game, missionAt(0), at(TOWER.at + TOWER.length + 60));

    expect(under.hider.fled).toBe(true);
    expect(under.flushed.tick).toBeLessThan(-1000);
  });

  it('are laid once, however often he is set down past them', () => {
    road = toppleGame();
    const { game, at } = road;
    settleTopples(game, missionAt(0), at(700));
    settleTopples(game, missionAt(0), at(720));

    expect(game.terrain.platforms).toHaveLength(1);
  });

  it('stand wherever he is, if they leave no bridge', () => {
    road = toppleGame({ topples: [{ ...TOWER, deck: undefined }] });
    const { game, at } = road;
    seekTo(game, missionAt(0), at(TOWER.at + TOWER.length + 60));

    expect(game.topples[0].state).toBe('standing');
    expect(game.terrain.platforms).toEqual([]);
  });

  it('leave a road without any as it is', () => {
    road = toppleGame({ topples: [] });
    const { game } = road;
    const { terrain } = game;
    settleTopples(game, missionAt(0), 700);

    expect(game.terrain).toBe(terrain);
  });
});
