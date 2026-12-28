import { describe, expect, it } from 'vitest';
import { basicDemosOf } from '../../../src/data/move-demos/basics.js';
import { demosOf, pickDemo } from '../../../src/data/move-demos/index.js';
import { moveDemosOf } from '../../../src/data/move-demos/moves.js';
import { createDemoGame } from '../../../src/sim/demo/demo-game.js';
import { createDemoPlayer } from '../../../src/sim/demo/demo-player.js';
import { createPlayingGame } from '../../support/test-game.js';

const HERO = 'blossomronin';
const LONGEST = 600;

const SHOWN_ALL_ROUND = [
  ['combo', demosOf, 'turn'],
  ['combo', demosOf, 'S2'],
  ['button', basicDemosOf, 'sweep'],
  ['move', moveDemosOf, 'L3'],
  ['move', moveDemosOf, 'DL'],
  ['move', moveDemosOf, 'S2'],
];

function playOnce(demo, aim) {
  const { settings, device, missionIndex } = createPlayingGame();
  const game = createDemoGame(
    { settings: { ...settings, aim }, device, missionIndex },
    { heroId: HERO, demo },
  );
  const player = createDemoPlayer(game, demo);
  const raiders = game.fighters.filter(({ side }) => side === 'enemy');
  const sides = raiders.map(({ x }) => Math.sign(x - game.player.x));

  for (let i = 0; i < LONGEST && player.rested === 0; i++) {
    player.tick();
  }

  return { sides, missed: raiders.filter(({ hp, maxHp }) => hp === maxHp) };
}

describe('Blossom Ronin in How to play', () => {
  it.each(SHOWN_ALL_ROUND)(
    'hits in front and behind in the %s demo, with auto-aim off and on',
    (_, demosFor, id) => {
      const demo = pickDemo(demosFor(HERO), id);

      for (const aim of [false, true]) {
        const { sides, missed } = playOnce(demo, aim);

        expect(sides, `auto-aim ${aim}`).toEqual([1, -1]);
        expect(missed, `auto-aim ${aim}`).toEqual([]);
      }
    },
  );
});
