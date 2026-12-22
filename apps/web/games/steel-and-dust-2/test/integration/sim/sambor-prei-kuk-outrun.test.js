import { describe, expect, it } from 'vitest';
import { toppleSpan } from '../../../src/data/topples.js';
import { isWall } from '../../../src/sim/stage/terrain.js';
import { routeGame, startAt, step } from '../../support/route-walker.js';
import { SAMBOR, zoneOf } from '../../support/sambor-route.js';

// 0.27 s to see the pier start to come and turn round, 0.4 s for a hero who first looks up at what
// he has done
const QUICK = 16;
const SLOW = 24;
const JUMP_HELD = 16;
const AHEAD = 8;

function runOn(game, direction) {
  const { player } = game;
  const { held, pressed } = game.input;
  held[direction < 0 ? 'left' : 'right'] = true;
  if (!player.airborne && isWall(game.terrain, player.x + direction * AHEAD, player.y)) {
    pressed.jump = true;
    held.jump = true;
    player.jumpedAt = game.tickCount;
  }

  held.jump = held.jump && game.tickCount - player.jumpedAt < JUMP_HELD;
  step(game);
}

// the zone's own tower, with only the last of its shores still up
function onItsLastShore(scene) {
  const { game, zone } = routeGame(SAMBOR.theme, zoneOf(scene));
  const topple = game.topples.find(({ x }) => x > zone.left && x < zone.right);
  const last = topple.shores.at(-1);
  topple.shores.forEach((shore) => Object.assign(shore, { standing: shore === last }));

  return { game, topple, last };
}

// he strikes the last shore out from `beside` it, and runs once he has seen what he did
function fellAndRun(scene, { beside, direction, reacts }) {
  const { game, topple, last } = onItsLastShore(scene);
  startAt(game, last.x + beside);
  game.player.facing = -Math.sign(beside);
  game.input.pressed.light = true;
  for (let i = 0; i < 12 && topple.state === 'standing'; i++) {
    step(game);
  }

  const struck = topple.state;
  step(game, reacts);
  for (let i = 0; i < 120 && topple.state !== 'down'; i++) {
    runOn(game, direction);
  }

  return { struck, topple, player: game.player };
}

describe("the Fig Ruin's leaning pier", () => {
  it.each([18, 22, 26, 30, 34])(
    'lets a hero who struck its shore out from %i px past it run on away from it, unhurt',
    (beside) => {
      const run = { beside, direction: 1, reacts: QUICK };
      const { struck, topple, player } = fellAndRun('fig', run);

      expect(struck).toBe('giving');
      expect(player.x).toBeGreaterThan(toppleSpan(topple).to);
      expect(player.hp).toBe(player.maxHp);
    },
  );

  it.each([-14, 12, 22, 34])(
    'and one who stood %i px from it run back under it to the plinth',
    (beside) => {
      const run = { beside, direction: -1, reacts: QUICK };
      const { struck, topple, player } = fellAndRun('fig', run);

      expect(struck).toBe('giving');
      expect(player.x).toBeLessThan(toppleSpan(topple).from);
      expect(player.hp).toBe(player.maxHp);
    },
  );
});

describe("the Moat's leaning shell", () => {
  it.each([
    [12, -1],
    [18, -1],
    [-24, 1],
    [-30, 1],
  ])(
    'lets a hero slow to look up, who struck its last shore out from %i px, run out under it',
    (beside, direction) => {
      const { struck, player } = fellAndRun('moat', { beside, direction, reacts: SLOW });

      expect(struck).toBe('giving');
      expect(player.hp).toBe(player.maxHp);
    },
  );
});
