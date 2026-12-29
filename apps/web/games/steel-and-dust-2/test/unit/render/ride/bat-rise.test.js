import { describe, expect, it } from 'vitest';
import { PB_HOIST } from '../../../../src/data/backdrops/phnom-banan-hoist.js';
import { climbingBat } from '../../../../src/render/ride/bat-flights.js';
import { darkOf, drawBatRise } from '../../../../src/render/ride/bat-rise.js';
import { pieceOf, rideCanvas } from '../../../support/ride-canvas.js';

const { show } = PB_HOIST;
const LENGTH = 960;
const FLOOR = 152;
const TRAVEL = 1256;
const FLIGHT = { paces: [2, 3], until: 300, rush: 90 };

const fx = {
  'ride-bats': pieceOf('bats', 264, 264),
  'ride-bats-far': pieceOf('far', 816, 216),
  'ride-bat-great': pieceOf('great', 460, 92),
  'ride-dark': pieceOf('dark', 768, 440),
  'ride-weight': pieceOf('weight', 37, 60),
  'ride-rope': pieceOf('rope', 5, 8),
};

function playedAt(time, { plane = 'near', progress = 0.7, sprites = fx } = {}) {
  const { painter, drawn } = rideCanvas();
  const place = { floor: FLOOR, screenX: 64, cameraX: 7560 };
  drawBatRise(painter, {
    scene: {
      theme: 'phnomBanan',
      game: { tickCount: time },
      backdrop: { zoneScenes: { fx: sprites }, bats: null },
    },
    ride: {
      kind: 'lift',
      time,
      length: LENGTH,
      brace: 30,
      from: place,
      to: place,
      carrier: { x: 7584, width: 80 },
    },
    layout: { scroll: Math.round(progress * TRAVEL), travel: TRAVEL, progress },
    show,
    plane,
  });

  return drawn;
}

const named = (drawn, name) => drawn.filter(({ image }) => image?.name === name);

describe('a bat that leaves with the hoist', () => {
  const heights = (i) =>
    Array.from({ length: 90 }, (_, tick) => climbingBat(i, tick + 90, FLIGHT)).filter(Boolean);

  it('climbs the screen and never turns back', () => {
    for (const i of [0, 7, 19]) {
      const seen = heights(i);
      const falls = seen.filter(({ y, seed }, at) => {
        const last = seen[at - 1];

        return last && last.seed === seed && y > last.y;
      });

      expect(falls).toEqual([]);
    }
  });

  it('is not there before its time, nor sets out once the flight is over', () => {
    expect(climbingBat(3, -1, FLIGHT)).toBeNull();
    for (let i = 0; i < 40; i++) {
      expect(climbingBat(i, FLIGHT.until + 170, FLIGHT)).toBeNull();
    }
  });

  it('flies the same way every time it is drawn', () => {
    expect(climbingBat(5, 140, FLIGHT)).toEqual(climbingBat(5, 140, FLIGHT));
  });
});

describe('the bats round the hoist', () => {
  it('are not there yet when it sets off', () => {
    expect(named(playedAt(100), 'bats')).toEqual([]);
    expect(named(playedAt(100, { plane: 'far' }), 'bats')).toEqual([]);
  });

  it('rise behind the heroes and before them, more of them behind', () => {
    const time = LENGTH - show.lasts + 220;
    const before = named(playedAt(time), 'bats').length;

    expect(before).toBeGreaterThan(15);
    expect(named(playedAt(time, { plane: 'far' }), 'bats').length).toBeGreaterThan(before);
  });

  it('are gone as it lands, but for a last few high up', () => {
    const left = named(playedAt(LENGTH, { progress: 1 }), 'bats');

    expect(left.length).toBeLessThan(8);
  });

  it('draw nothing while their pictures are still on the way', () => {
    const drawn = playedAt(LENGTH - 200, { sprites: {} });

    expect(drawn.filter(({ image }) => image)).toEqual([]);
  });
});

describe('the dark that comes with them', () => {
  const [from, full, going, gone] = show.dark.ticks;

  it('comes, holds and goes before the hoist lands', () => {
    expect(darkOf(show, from)).toBe(0);
    expect(darkOf(show, full)).toBe(show.dark.most);
    expect(darkOf(show, going)).toBe(show.dark.most);
    expect(darkOf(show, gone)).toBe(0);
    expect(gone).toBeLessThan(show.lasts);
  });

  it('keeps its round of light on the lantern', () => {
    const [dark] = named(playedAt(LENGTH - show.lasts + full), 'dark');
    const { image } = fx['ride-dark'];

    expect(dark.x + image.width / 2).toBe(64 + show.dark.lamp[0]);
    expect(dark.y + image.height / 2).toBe(FLOOR + show.dark.lamp[1]);
  });
});

describe('the counterweight', () => {
  const topAt = (progress) => named(playedAt(400, { progress }), 'weight')[0]?.y;

  it('comes down past the deck at twice the pace of the wall', () => {
    expect(topAt(show.weight.at)).toBe(show.weight.level);
    expect(topAt(show.weight.at + 0.02) - topAt(show.weight.at)).toBe(Math.round(0.04 * TRAVEL));
  });

  it('is not there before it comes, and hangs its rope from then on', () => {
    expect(topAt(0.3)).toBeUndefined();
    expect(named(playedAt(400, { progress: 0.95 }), 'rope').length).toBeGreaterThan(10);
  });
});
