import { describe, expect, it } from 'vitest';
import { demosOf, pickDemo } from '../../../src/data/move-demos/index.js';
import { moveDemosOf } from '../../../src/data/move-demos/moves.js';
import { createDemoGame } from '../../../src/sim/demo/demo-game.js';
import { createDemoPlayer } from '../../../src/sim/demo/demo-player.js';
import { createPlayingGame } from '../../support/test-game.js';

const HERO = 'blue';
const LONGEST = 600;
const AIMS = [false, true];

function openDemo(demo, aim) {
  const { settings, device, missionIndex } = createPlayingGame();
  const game = createDemoGame(
    { settings: { ...settings, aim }, device, missionIndex },
    { heroId: HERO, demo },
  );
  const raiders = game.fighters.filter(({ side }) => side === 'enemy');

  return { game, raiders, player: createDemoPlayer(game, demo) };
}

function iceChangesOf(demo, aim) {
  const { game, raiders, player } = openDemo(demo, aim);
  const changes = [];
  let before = raiders.map(() => false);

  for (let i = 0; i < LONGEST && player.step + player.rested < demo.steps.length + 60; i++) {
    player.tick();
    const now = raiders.map(({ frozen }) => Boolean(frozen));
    now.forEach((frozen, raider) => {
      if (frozen !== before[raider]) {
        const { airborne } = raiders[raider];
        changes.push({ raider, frozen, airborne, heroMove: game.player.move?.id });
      }
    });
    before = now;
  }

  return changes;
}

const combo = (id) => pickDemo(demosOf(HERO), id);
const move = (id) => pickDemo(moveDemosOf(HERO), id);

describe.each(AIMS)('Blue Shade in How to play, with auto-aim %s', (aim) => {
  it.each([
    ['Combos', combo('S3')],
    ['Moves', move('S3')],
  ])('breaks the ice of a frozen raider with the thrust of Shatterpoint in %s', (_, demo) => {
    const last = iceChangesOf(demo, aim).at(-1);

    expect(last).toMatchObject({ frozen: false, heroMove: 'S3' });
  });

  it('freezes a raider in the air, and his ice breaks', () => {
    const [inTheAir, broken] = iceChangesOf(combo('air'), aim);

    expect(inTheAir).toMatchObject({ frozen: true, airborne: true, heroMove: 'AK' });
    expect(broken).toMatchObject({ frozen: false });
  });

  it('keeps both raiders in the same ice through all four cuts of Long ice', () => {
    const changes = iceChangesOf(combo('hold'), aim);

    expect(changes.map(({ raider, frozen }) => [raider, frozen])).toEqual([
      [0, true],
      [1, true],
      [0, false],
      [1, false],
    ]);
  });

  it('freezes all three in the line with Iai Rush, and all the ice breaks', () => {
    const changes = iceChangesOf(combo('rush'), aim);
    const wentIn = changes.filter(({ frozen }) => frozen).map(({ raider }) => raider);
    const cameOut = changes.filter(({ frozen }) => !frozen).map(({ raider }) => raider);

    expect(wentIn.toSorted()).toEqual([0, 1, 2]);
    expect(cameOut.toSorted()).toEqual([0, 1, 2]);
  });
});
