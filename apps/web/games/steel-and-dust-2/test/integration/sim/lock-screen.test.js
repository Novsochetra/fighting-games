import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { lockScreen, slideLock } from '../../../src/sim/stage/lock-screen.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';

const SLIDE = 120;

// the hero has run on to the end of the zone, where the camera stops by itself
function atTheLastWave(scene) {
  const { game, zone } = openZone(zoneOf(scene));
  game.arena = { left: zone.left, right: zone.right };
  game.player.x = zone.right - 40;
  lockScreen(game, zone.waves.at(-1));

  return { game, zone, end: zone.right - VIEW_WIDTH };
}

function slide(game) {
  const lefts = [];
  for (let i = 0; i < SLIDE; i++) {
    slideLock(game);
    lefts.push(game.arena.left);
  }

  return lefts;
}

describe('the screen the last raiders of a zone are fought on', () => {
  it.each([
    ['the gate of the road', 'road', 84],
    ['the hall of the galleries, short of the kept shrine', 'gallery', 23],
    ['the roof past the barricade', 'wall', 68],
  ])('slides on to %s, past the end of the zone, and never jumps', (_, scene, past) => {
    const { game, end } = atTheLastWave(scene);
    expect(game.arena.left).toBe(end);

    const lefts = slide(game);
    expect(lefts.at(-1)).toBe(end + past);
    expect(game.arena).toEqual({ left: end + past, right: end + past + VIEW_WIDTH });
    expect(Math.max(...lefts.map((left, i) => left - (lefts[i - 1] ?? end)))).toBeLessThanOrEqual(
      2,
    );
  });

  it('waits for a hero at its left edge, and slides on once he has come away from it', () => {
    const { game, end } = atTheLastWave('road');
    game.player.x = end + 24;
    expect(slide(game).at(-1)).toBeLessThan(game.player.x - 16);

    game.player.x = end + 200;
    expect(slide(game).at(-1)).toBe(end + 84);
  });

  it('slides on from the one the wave before was fought on, and never back to one behind it', () => {
    const { game, end } = atTheLastWave('wall');
    const fought = { left: end - 60, right: end - 60 + VIEW_WIDTH };
    game.arena = fought;
    lockScreen(game, { lockAt: fought.left - 30 });
    expect(game.arena).toEqual(fought);

    lockScreen(game, { lockAt: end });
    expect(game.arena).toEqual({ ...fought, slidesTo: end });
    expect(slide(game)[SLIDE - 1]).toBe(end);
  });

  it('is the one he is on where the wave names none', () => {
    const { game, zone, end } = atTheLastWave('wall');
    game.arena = { left: zone.left, right: zone.right };
    lockScreen(game, {});
    slide(game);

    expect(game.arena).toEqual({ left: end, right: end + VIEW_WIDTH });
  });
});
