import { describe, expect, it } from 'vitest';
import { PB_FALL } from '../../../../src/data/backdrops/phnom-banan-fall.js';
import { drawDarkFall } from '../../../../src/render/ride/dark-fall.js';
import { pieceAt } from '../../../../src/render/ride/falling-pieces.js';
import { pieceOf, rideCanvas } from '../../../support/ride-canvas.js';

const { show } = PB_FALL;
const LENGTH = 206;
const BRACE = 56;
const TRAVEL = 216 + PB_FALL.shaft.height;

const fx = {
  'ride-bats': pieceOf('bats', 264, 264),
  'ride-boards': pieceOf('boards', 352, 176),
  'ride-stones': pieceOf('stones', 88, 132),
  'ride-ring': pieceOf('ring', 184, 1152),
  'ride-cold': pieceOf('cold', 384, 150),
  'ride-slits': pieceOf('slits', 112, 40),
};

function playedAt(time, { plane = 'near', progress = 0.4 } = {}) {
  const { painter, drawn } = rideCanvas();
  const place = { floor: 168, screenX: 60, cameraX: 6108 };
  drawDarkFall(painter, {
    scene: { theme: 'phnomBanan', backdrop: { zoneScenes: { fx } } },
    ride: {
      kind: 'fall',
      time,
      length: LENGTH,
      brace: BRACE,
      from: place,
      to: place,
      carrier: { x: 6128, width: 80 },
    },
    layout: { scroll: Math.round(progress * TRAVEL), shaftHeight: PB_FALL.shaft.height },
    show,
    plane,
  });

  return drawn;
}

const named = (drawn, name) => drawn.filter(({ image }) => image?.name === name);

describe('the planks before they go', () => {
  it('let the light through, stronger the longer they groan', () => {
    const [early] = named(playedAt(8), 'slits');
    const [late] = named(playedAt(50), 'slits');

    expect(late.alpha).toBeGreaterThan(early.alpha);
    expect(named(playedAt(BRACE + 1), 'slits')).toEqual([]);
  });

  it('drop nothing but grit yet', () => {
    const drawn = playedAt(40);

    expect(named(drawn, 'boards')).toEqual([]);
    expect(named(drawn, 'bats')).toEqual([]);
  });
});

describe('what goes down with the heroes', () => {
  it('falls at speeds of its own, some faster than they and some slower', () => {
    const moves = Array.from({ length: 30 }, (_, i) =>
      [0, 1].map((tick) => pieceAt(i, 80 + tick, { floor: 120, loose: 60 })),
    )
      .filter(([now, next]) => now && next)
      .map(([now, next]) => next.y - now.y);

    expect(Math.min(...moves)).toBeLessThan(-0.5);
    expect(Math.max(...moves)).toBeGreaterThan(0.5);
  });

  it('shows boards and stones behind them and before them', () => {
    for (const plane of ['far', 'near']) {
      const drawn = playedAt(BRACE + 60, { plane });

      expect(named(drawn, 'boards').length, plane).toBeGreaterThan(0);
      expect(named(drawn, 'stones').length, plane).toBeGreaterThan(0);
    }
  });

  it('starts the bats up past them half way down, and leaves them in peace as they land', () => {
    const batsAt = (time) => named(playedAt(time, { plane: 'far' }), 'bats').length;

    expect(batsAt(BRACE + show.bats[0] + 34)).toBeGreaterThan(20);
    expect(batsAt(BRACE + 10)).toBe(0);
  });
});

describe('the ring of light far below', () => {
  const ringAt = (elapsed, progress) =>
    named(playedAt(BRACE + elapsed, { plane: 'far', progress }), 'ring')[0];

  it('grows from one step of its sheet to the last', () => {
    const { steps, ticks } = show.ring;
    const rows = fx['ride-ring'].image.height / steps;

    expect(ringAt(ticks[0], 0.1).from[1]).toBe(0);
    expect(ringAt(60, 0.4).from[1]).toBeGreaterThan(0);
    expect(ringAt(ticks[1], 0.8).from[1]).toBe(rows * (steps - 1));
  });

  it('throws its light over the cave ahead too, so it ends on no line, and goes as he comes out', () => {
    const lightAt = (progress) =>
      named(playedAt(BRACE + 116, { plane: 'far', progress }), 'cold').at(0);
    const [before, meets] = [0.7, 0.86].map(lightAt);

    expect([before, meets].map(({ y }) => y + fx['ride-cold'].image.height)).toEqual([216, 216]);
    expect(before.alpha).toBeCloseTo(show.glow.most);
    expect(meets.alpha).toBeLessThan(before.alpha);
    expect(lightAt(0.94)?.alpha ?? 0).toBe(0);
  });

  it('is behind him once he has come out through it', () => {
    expect(ringAt(118, 0.9).alpha).toBeGreaterThan(0.5);
    expect(ringAt(148, 1)).toBeUndefined();
  });

  it('breaks over the screen once, as the open cave comes up round him', () => {
    const flashAt = (progress) =>
      playedAt(BRACE + 120, { progress }).filter(({ width }) => width === 384);

    expect(flashAt(0.6)).toEqual([]);
    expect(flashAt(0.9)).toHaveLength(1);
    expect(flashAt(1)).toEqual([]);
  });
});
