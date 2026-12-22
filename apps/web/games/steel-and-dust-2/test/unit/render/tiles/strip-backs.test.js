import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { finishSteps } from '../../../../src/lib/steps.js';
import { stripBackSteps } from '../../../../src/render/tiles/strip-backs.js';
import { RecordingCanvas } from '../../../support/recording-canvas.js';
import { drawnBy, stripLook } from '../../../support/strip-kit.js';
import { buildTerrain } from '../../../support/terrain-game.js';

// a road at 0, a bank 64 high from x 256 on
const terrain = buildTerrain({
  ground: [
    [0, 0],
    [256, 0],
    [256, 64],
    [900, 64],
  ],
});
const wall = (from, to, topRise, extra = {}) => ({
  from,
  to,
  top: GROUND_Y - topRise,
  bottom: GROUND_Y,
  texture: null,
  ...extra,
});

function drawnBacks(backs, { hollows = [], masses = [], textures = {} } = {}) {
  let sheet = null;
  const sizes = [];
  const tiles = {
    backs: textures,

    createCanvas: (width, height) => {
      sheet = Object.assign(new RecordingCanvas(), { width, height });
      sizes.push([width, height]);

      return sheet;
    },
  };
  const zone = { tiles: { backs, hollows } };
  const stretch = { from: 32, to: 480, zone, materials: [] };
  const looks = [null, stripLook()];
  const { log } = drawnBy((context) =>
    finishSteps(stripBackSteps(context, { stretch, terrain, tiles, looks, masses })),
  );
  const draws = (sheet?.recording.log ?? [])
    .map((call) => call.match(/^drawImage\(([\w-]+),(.*)\)$/))
    .filter(Boolean)
    .map(([, name, args]) => [name, ...args.split(',').map(Number)]);

  return { log, draws, sheet, sizes };
}

const rims = ({ draws }) => draws.filter(([name]) => name === 'kit');
const fills = ({ draws }) => draws.filter(([name]) => name === 'kit-fill');
// a fill is laid out of step with the ground's, so its place is moved back by that step
const leftOf = ([, , , , , x]) => x - 40;

describe('the back walls of a strip kit', () => {
  it('end in rims of their own in the open, and behind the ground where it closes them', () => {
    const drawn = drawnBacks([wall(128, 256, 48)]);
    const sides = rims(drawn).filter(([, sx, sy]) => sy >= 32 && sy < 48 && (sx < 32 || sx >= 96));

    expect(new Set(sides.map(([, , , , , x]) => x))).toEqual(new Set([128, 136]));
    expect(Math.max(...fills(drawn).map((draw) => leftOf(draw) + draw[3]))).toBe(256 + 8);
    expect(Math.min(...fills(drawn).map(leftOf))).toBe(128 + 4);
  });

  it('wear the kit’s top and lips in the open, and no top under a block over them', () => {
    const lipsOf = (drawn) => rims(drawn).filter(([, , sy]) => sy === 0);
    const roof = { from: 128, to: 256, top: 100, bottom: 150 };

    expect(lipsOf(drawnBacks([wall(128, 256, 48)]))).toHaveLength(8);
    expect(lipsOf(drawnBacks([wall(128, 256, 48)], { masses: [roof] }))).toHaveLength(0);
  });

  it('go on under the screen’s foot, for a ride that shows it', () => {
    const deep = wall(300, 400, 40, { bottom: 216 });
    const drawn = drawnBacks([deep], {
      hollows: [{ from: 304, to: 400, bottom: GROUND_Y - 24, floor: 240 }],
    });

    expect(Math.max(...fills(drawn).map((draw) => draw[6] - 24 + draw[8]))).toBeGreaterThan(232);
  });

  it('show a painting as it was painted, cut to the wall', () => {
    const painting = { ready: true, image: { recordingId: () => 'lit', width: 100, height: 80 } };
    const { sheet } = drawnBacks([wall(128, 250, 48, { texture: 'cell' })], {
      textures: { cell: painting },
    });
    const { log } = sheet.recording;
    const shade = log.findIndex((call) => call.startsWith('fillRect('));
    const laid = log.filter((call) => call.startsWith('drawImage(lit'));

    expect(laid).toEqual([
      'drawImage(lit,0,32,100,48,128,136,100,48)',
      'drawImage(lit,0,32,22,48,228,136,22,48)',
    ]);
    expect(log.indexOf(laid[0])).toBeGreaterThan(shade);
  });

  it('are laid on a sheet of their own, let go once laid, and not at all where there are none', () => {
    const { log, sheet, sizes } = drawnBacks([wall(128, 256, 48)]);

    expect(sizes).toEqual([[448, 248]]);
    expect([sheet.width, sheet.height]).toEqual([0, 0]);
    expect(log).toHaveLength(1);
    expect(drawnBacks([]).log).toEqual([]);
  });
});
