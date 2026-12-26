import { describe, expect, it } from 'vitest';
import { drawShoals, drawShoalsOver } from '../../../../../src/render/scene/clear-water/shoals.js';
import { clearArt } from '../../../../support/clear-art.js';
import { sketchContext } from '../../../../support/flood-art.js';
import { rowAt } from '../../../../support/flood-game.js';
import { placeOf, standingRoad } from '../../../../support/basin-road.js';

const { mission, terrain } = standingRoad();
const LEFT = placeOf(mission, 1, 0);
const POOL = placeOf(mission, 1, 56) - LEFT;

const shoalAt = (more = {}) => ({
  x: [POOL - 30, POOL + 30],
  y: 170,
  count: 4,
  ticks: 400,
  ...more,
});

function swum(shoal, { ticks, player = null, boats = [], fighters = [], ride = null }) {
  const game = { terrain, boats, player, fighters };
  const frames = [];
  for (let tick = 0; tick < ticks; tick++) {
    game.gallop = ride && { run: ride(tick) };
    const context = sketchContext();
    const look = { game, art: clearArt(), left: LEFT, cameraX: LEFT + POOL - 190, tick };
    drawShoals(context, [shoal], look);
    frames.push(context.drawn);
  }

  return frames;
}

const middle = (drawn) => drawn.reduce((sum, { at }) => sum + at[0], 0) / drawn.length;
const isLeftward = ({ name }) => name.endsWith('turned');

describe('a shoal', () => {
  it('goes to and fro in its water, as many fish as it counts', () => {
    const frames = swum(shoalAt(), { ticks: 400 });
    expect(frames.every((drawn) => drawn.length === 4)).toBe(true);
    const places = frames.map(middle);
    expect(Math.max(...places) - Math.min(...places)).toBeGreaterThan(40);
  });

  it('turns as one: within a few ticks of the first fish the last has turned too', () => {
    const frames = swum(shoalAt(), { ticks: 400 });
    const mixed = frames.filter((drawn) => drawn.some(isLeftward) && !drawn.every(isLeftward));
    expect(mixed.length).toBeGreaterThan(0);
    expect(mixed.length).toBeLessThan(24);
  });

  it('darts off from a hero who stands in the water by it, but not out of its bounds', () => {
    const within = [POOL - 40, POOL + 60];
    const player = { x: LEFT + POOL - 10, y: rowAt(8) };
    const [calm, fled] = [null, player].map((hero) =>
      swum(shoalAt({ within }), { ticks: 40, player: hero }).map(middle),
    );
    const away = (places) => Math.abs(places[39] - (player.x - 4));
    expect(away(fled)).toBeGreaterThan(away(calm) + 20);
    expect(fled[39]).toBeLessThan(LEFT + within[1] + 12);
  });

  it('makes way for one who lives in the pools, and for no other raider on the road over it', () => {
    const over = { x: LEFT + POOL - 10, y: rowAt(0) - 60 };
    const [calm, raider, naga] = [[], [over], [{ ...over, pool: {} }]].map((fighters) =>
      swum(shoalAt(), { ticks: 40, fighters }).map(middle),
    );

    expect(raider).toEqual(calm);
    expect(Math.abs(naga[39] - over.x)).toBeGreaterThan(Math.abs(calm[39] - over.x) + 20);
  });

  it('is not seen where no water stands over it', () => {
    expect(swum(shoalAt({ y: 120 }), { ticks: 1 })).toEqual([[]]);
  });

  it('shows as much of itself over the tint as it `shows`, in the same places, and nothing more', () => {
    const look = { game: { terrain }, art: clearArt(), left: LEFT, cameraX: LEFT + POOL - 190 };
    const [under, over] = [drawShoals, drawShoalsOver].map((draw) => {
      const context = sketchContext();
      draw(context, [shoalAt({ shows: 0.5 })], { ...look, tick: 40 });

      return context;
    });

    expect(over.drawn).toEqual(under.drawn.map((fish) => ({ ...fish, alpha: 0.5 })));
    expect(over.globalAlpha).toBe(1);

    const context = sketchContext();
    drawShoalsOver(context, [shoalAt()], { ...look, tick: 40 });
    expect(context.drawn).toEqual([]);
  });

  describe('that goes along with a raft', () => {
    const boats = [{ x: LEFT + POOL }];
    const aboard = (more = {}) => shoalAt({ x: [-10, 10], aboard: true, ...more });

    it('races as long as the water goes by', () => {
      const ride = () => ({ speed: 2, way: 500 });
      const [drawn] = swum(aboard(), { ticks: 1, boats, ride });
      expect(drawn).toHaveLength(4);
      expect(drawn.some(isLeftward)).toBe(false);
      expect(swum(aboard(), { ticks: 1, ride })).toEqual([[]]);
    });

    it('turns back to the open lake once the raft has landed, slowly at first', () => {
      const ride = (tick) => ({ speed: Math.max(0, 1 - tick / 40), way: 500 });
      const frames = swum(aboard({ y: 185 }), { ticks: 160, boats, ride });
      const places = frames.filter((drawn) => drawn.length === 4).map(middle);

      expect(frames[10].some(isLeftward)).toBe(false);
      expect(frames[90].every(isLeftward)).toBe(true);
      expect(Math.abs(places[41] - places[40])).toBeLessThanOrEqual(1);
      expect(places[40] - places[60]).toBeLessThan(12);
      expect(places[40] - places[90]).toBeGreaterThan(16);
    });

    it('is long gone from a raft that lies at its mooring when it is first seen', () => {
      const ride = () => ({ speed: 0, way: 500 });
      const [drawn] = swum(aboard(), { ticks: 1, boats, ride });
      expect(drawn.every(({ at }) => at[0] < LEFT + POOL - 300)).toBe(true);
    });
  });
});
