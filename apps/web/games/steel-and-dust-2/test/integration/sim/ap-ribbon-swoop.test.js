import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { bendAt } from '../../../src/sim/bosses/ap-ribbon.js';
import { lineOf } from '../../../src/render/fighters/ap-ribbon-light.js';
import { lookOf } from '../../../src/render/fighters/ap-look.js';
import { chinOf } from '../../../src/sim/bosses/ap-chin.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { COURT, apCourt } from '../../support/ap-court.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const COMES = 360;
const LINK = 6;

const originalRandom = Math.random;
let leave = () => {};
beforeEach(() => {
  Math.random = seededRandom(7);
});
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

function hovering({ at, from }) {
  const setting = apCourt({ at, court: { ...COURT, fences: [] } });
  ({ leave } = setting);
  const { game, left } = setting;
  runTicks(game, COMES);
  const { boss } = game;
  Object.assign(boss, { x: left + from, y: groundAt(game.terrain, left + from) - 82 });
  runTicks(game, 1);

  return { game, boss, hero: game.player };
}

function filmed(spot, id) {
  const { game, boss, hero } = hovering(spot);
  startMove(game, boss, id);
  const film = [];
  while (boss.move?.id === id && film.length < 220) {
    runTicks(game, 1);
    hero.hp = hero.maxHp;
    film.push({
      time: boss.moveTime,
      chin: chinOf(boss),
      facing: boss.facing,
      links: boss.ribbon.map((link) => ({ ...link })),
      line: lineOf(boss, { ...lookOf(boss), tick: game.tickCount }),
    });
  }

  return film;
}

const SPOTS = [
  { at: 190, from: 320 },
  { at: 250, from: 80 },
];
const bendsOf = ({ chin, links }) => {
  const points = [chin, ...links];

  return links.slice(1).map((link, i) => Math.abs(bendAt(points[i], points[i + 1], link)));
};
// how far the farthest spot of a line is off the straight way from its first to its last
function bowOf(line) {
  const [from, to] = [line[0], lastOf(line)];
  const [dx, dy] = [to.x - from.x, to.y - from.y];
  const long = Math.hypot(dx, dy);

  return Math.max(
    ...line.map(({ x, y }) => Math.abs((x - from.x) * dy - (y - from.y) * dx) / long),
  );
}

const degrees = (angle) => (angle * 180) / Math.PI;
const lastOf = (list) => list[list.length - 1];

describe('the ribbon of her light through a swoop', () => {
  it.each(SPOTS)('has no elbow in it, a swoop from $from or a lash', (spot) => {
    for (const id of ['apSwoop', 'hairLash', 'hairLashTwice', 'apWisps']) {
      for (const shot of filmed(spot, id)) {
        expect(degrees(Math.max(...bendsOf(shot))), `${id} ${shot.time}`).toBeLessThan(36);
      }

      leave();
    }
  });

  // it lay as a bar twice as long as her face
  it.each(SPOTS)('is no longer than twelve short links from $from', (spot) => {
    for (const { chin, links } of filmed(spot, 'apSwoop')) {
      const end = lastOf(links);
      expect(Math.hypot(end.x - chin.x, end.y - chin.y)).toBeLessThanOrEqual(12 * LINK + 0.01);
    }
  });

  // ruled from her chin back it looked like a straw stuck in it, the stiffest thing in the picture
  it.each(SPOTS)('is never a straight bar while she flies from $from', (spot) => {
    for (const { time, line } of filmed(spot, 'apSwoop')) {
      if (time > 40 && time < 183) {
        expect(bowOf(line), `tick ${time}`).toBeGreaterThan(2);
      }
    }
  });

  it.each(SPOTS)(
    'comes in behind her over a few ticks, its end the last of it, from $from',
    (spot) => {
      const film = filmed(spot, 'apSwoop');
      const behind = (time) => {
        const { chin, links, facing } = film.find((shot) => shot.time === time);

        return (chin.x - lastOf(links).x) * facing;
      };
      expect(behind(42)).toBeLessThan(40);
      expect(behind(50)).toBeGreaterThan(40);
    },
  );

  // it was a taut line still when she had stopped and her hair was falling
  it.each(SPOTS)(
    'falls in a curve as she stops, and hangs before the move is over, from $from',
    (spot) => {
      const film = filmed(spot, 'apSwoop');
      const { chin, links } = film.find(({ time }) => time === 167);
      const slopes = [chin, ...links].slice(1).map((link, i) => {
        const ahead = i ? links[i - 1] : chin;

        return Math.abs(link.x - ahead.x);
      });
      expect(Math.max(...slopes) - Math.min(...slopes)).toBeGreaterThan(1);

      const last = lastOf(film);
      expect(Math.abs(lastOf(last.links).x - last.chin.x)).toBeLessThan(14);
      expect(lastOf(last.links).y - last.chin.y).toBeGreaterThan(40);
    },
  );
});
