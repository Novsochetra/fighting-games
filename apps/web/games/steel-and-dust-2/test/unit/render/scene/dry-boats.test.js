import { describe, expect, it } from 'vitest';
import { BOAT_READY_COLORS } from '../../../../src/art/ride-colors.js';
import { BOAT_KINDS, DRY_BED } from '../../../../src/data/boats.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBoatsReady } from '../../../../src/render/scene/boat-ready.js';
import { drawBoats, loadBoatSprites } from '../../../../src/render/scene/boats.js';
import { drawLake, drawLakeFront } from '../../../../src/render/scene/lake.js';
import { drawWakes } from '../../../../src/render/scene/lake-water.js';
import { useRide } from '../../../support/baray-ride.js';
import { withEverySheet } from '../../../support/every-sheet.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

useRide();

const newSheets = () =>
  withEverySheet(loadBoatSprites({ createImage: () => new FakeImage(), baseUrl: '' }));
const sheets = newSheets();
const elephant = { kind: 'elephant', x: 100, y: 112, width: 104, dry: true, moving: true, way: 0 };
const cart = { kind: 'oxCart', x: 60, y: 106, width: 76, dry: true, raiders: [], side: 1, way: 0 };

function record(draw, scene) {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context), { cameraX: 0, tick: 0, ...scene });

  return log;
}

const drawn = (log) =>
  log.flatMap((call) => call.match(/^drawImage\(img\(([^)]*)\)/)?.slice(1) ?? []);

// where a picture lands on the screen: a frame of a strip is drawn at the spot the context was moved to
function placesOf(log, file) {
  return log.flatMap((call, at) => {
    if (!call.startsWith(`drawImage(img(${file})`)) {
      return [];
    }

    const [x, y, width, height] = call.slice(0, -1).split(',').slice(-4).map(Number);
    const [, left = 0, top = 0] = log[at - 2]?.match(/^translate\(([^,]+),([^)]+)\)$/) ?? [];

    return [[x + Number(left), y + Number(top), width, height]];
  });
}

const placeOf = (log, file) => placesOf(log, file)[0];

describe('boats on a dry bed', () => {
  const log = record(drawBoats, { boats: [elephant, cart], sheets });

  it('draw the cart behind the bull, his head over his body and the deck over both', () => {
    expect(drawn(log)).toEqual([
      'ox-cart.png',
      'elephant.png',
      'elephant-head.png',
      'elephant-deck.png',
    ]);
  });

  it('draw the outer of two carts first, whichever came first', () => {
    const near = { ...cart, side: -1, x: 60, berth: 0 };
    const outer = { ...cart, side: -1, x: 20, berth: 1 };
    const lefts = [
      [near, outer],
      [outer, near],
    ].map((boats) =>
      placesOf(record(drawBoats, { boats, sheets }), 'ox-cart.png').map(([left]) => left),
    );

    expect(lefts[0][0]).toBeLessThan(lefts[0][1]);
    expect(lefts[1]).toEqual(lefts[0]);
  });

  it('draw a cart in chase before the bull, its ox whole at his heels, and its wreck behind him', () => {
    const chasing = { ...cart, side: -1, x: 10, state: 'docked' };
    const filesOf = (boats) => drawn(record(drawBoats, { boats, sheets }));

    expect(filesOf([chasing, elephant]).at(-1)).toBe('ox-cart.png');
    expect(filesOf([{ ...chasing, state: 'tipped' }, elephant]).at(-1)).toBe('elephant-deck.png');
  });

  it('stand on the bed with no water under them: no reflection, no foam, no turned cart', () => {
    const [, top, , height] = placeOf(log, 'elephant.png');

    expect(top + height).toBe(DRY_BED.level);
    expect(log.filter((call) => /^(globalAlpha|scale\(-1)/.test(call))).toEqual([]);
  });

  it('are drawn at the size their density says, the deck where the fighters stand', () => {
    const { density, frameWidth, deckLeft, topY } = BOAT_KINDS.elephant;
    const [left, top, width] = placeOf(log, 'elephant-deck.png');

    expect(width).toBe(frameWidth / density);
    expect([left + deckLeft / density, top + topY / density]).toEqual([elephant.x, elephant.y]);
  });

  it('show a cart tipped over as its wreck, its ox run off ahead, or back from a bank', () => {
    const tippedAt = (over) =>
      record(drawBoats, {
        boats: [{ ...cart, state: 'tipped', tippedAt: 10, ...over }],
        sheets,
        tick: 60,
      });
    const ahead = tippedAt();
    const back = tippedAt({ fleesBack: true });

    expect(drawn(ahead)).toEqual(['ox-free.png', 'ox-cart-wreck.png']);
    expect(placeOf(ahead, 'ox-free.png')[0]).toBeGreaterThan(cart.x + 100);
    expect(ahead).not.toContain('scale(-1,1)');
    expect(back).toContain('scale(-1,1)');
  });

  it('leave no strip of water over their bed, and no wake', () => {
    const image = { width: 64, height: 20, recordingId: () => 'img(lake)' };
    const lake = { water: { ready: true, image }, front: { ready: true, image } };
    const span = { from: 0, to: 900, level: DRY_BED.level, lake: true };
    const strips = (water) =>
      [drawLake, drawLakeFront].map((draw) => drawn(record(draw, { water: [water], lake })).length);

    expect(strips({ ...span, dry: true })).toEqual([0, 0]);
    expect(Math.min(...strips(span))).toBeGreaterThan(0);
    const game = {
      boats: [{ ...elephant, sailing: true, mooring: 900 }],
      terrain: { water: [span] },
    };
    expect(record(drawWakes, { game, sheets: {} })).toEqual([]);
  });
});

describe('the light on a boat that waits', () => {
  const colors = (log) => log.filter((call) => call.startsWith('fillStyle='));

  it('is gold over a boat that calls, until it sails', () => {
    const waiting = record(drawBoatsReady, { boats: [elephant] });

    expect(colors(waiting)).toContain(`fillStyle=${BOAT_READY_COLORS.arrow}`);
    expect(record(drawBoatsReady, { boats: [{ ...elephant, sailing: true }] })).toEqual([]);
    expect(record(drawBoatsReady, { boats: [{ ...elephant, kind: 'ferry' }] })).toEqual([]);
  });

  // a ring lay on the raft as a flat yellow slab
  it('lies on its own boards, in the wood of their tops, never over the joints', () => {
    const { boards } = BOAT_KINDS.elephant;
    const lit = [];
    let color = null;
    for (const call of record(drawBoatsReady, { boats: [elephant], tick: 20 })) {
      color = call.startsWith('fillStyle=') ? call.slice('fillStyle='.length) : color;
      if (call.startsWith('fillRect(') && color === BOAT_READY_COLORS.board) {
        lit.push(call.slice('fillRect('.length, -1).split(',').map(Number));
      }
    }

    expect(lit.length).toBeGreaterThan(20);
    expect(lit.every(([x, y]) => y === elephant.y + 1 && !boards.includes(x - elephant.x))).toBe(
      true,
    );
  });
});
