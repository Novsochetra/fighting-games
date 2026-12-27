import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { finishSteps } from '../../../../src/lib/steps.js';
import { layStripMass, stripGroundSteps } from '../../../../src/render/tiles/strip-ground.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnBy, gridOf, stripLook } from '../../../support/strip-kit.js';
import { buildTerrain } from '../../../support/terrain-game.js';

// a terrace 64 high between x 64 and 256, hollow under its middle down to 24 over the road
const terrain = buildTerrain({
  ground: [
    [64, 0],
    [64, 64],
    [256, 64],
    [256, 0],
  ],
});
const top = GROUND_Y - 64;
const hollow = { from: 96, to: 208, bottom: GROUND_Y - 24, floor: 240 };
const looks = [null, stripLook()];

const lay = (spec = {}, worn = looks) =>
  drawnBy((context) => {
    const { masses = [] } = spec;
    const layer = gridOf(terrain, spec);
    finishSteps(stripGroundSteps(context, { layer, terrain, looks: worn, masses }));
  });

const at = (draws, name, x, y) =>
  draws.filter((draw) => draw[0] === name && draw[5] === x && draw[6] === y);

describe('ground laid from a strip kit', () => {
  it('goes down a few columns a step, and comes out as it does laid at once', () => {
    const { context, log } = createRecordingContext(null);
    const steps = stripGroundSteps(context, { layer: gridOf(terrain), terrain, looks, masses: [] });
    const columnsAt = () =>
      new Set(
        log.filter((call) => /^drawImage\(kit-fill/.test(call)).map((call) => call.split(',')[5]),
      );
    const columns = [];
    for (let done = false; !done; columns.push(columnsAt().size)) {
      done = steps.next().done;
    }

    expect(columns[0]).toBeGreaterThan(0);
    expect(columns[1]).toBeGreaterThan(columns[0]);
    expect(columns.at(-1)).toBeGreaterThan(columns[0]);
    expect(log).toEqual(lay().log);
  });

  it('lays its material on the world’s own pixels, clear of its open sides', () => {
    const { draws } = lay();
    const fills = draws.filter(([name]) => name === 'kit-fill');

    expect(fills.every(([, sx, sy, , , x, y]) => sx === x % 32 && sy === y % 32)).toBe(true);
    expect(at(draws, 'kit-fill', 68, top + 2)).toHaveLength(1);
    expect(at(draws, 'kit-fill', 80, top + 8)).toEqual([['kit-fill', 16, 0, 16, 8, 80, top + 8]]);
  });

  it('runs its tops on from column to column under lips laid last', () => {
    const { draws, log } = lay();
    const tops = [96, 112, 128, 144, 160].map((x) => at(draws, 'kit', x, top)[0][1]);
    const lastLip = log.findLastIndex((call) => /^drawImage\(kit,\d+,0,16,16/.test(call));

    expect(tops).toEqual([48, 64, 16, 32, 48]);
    expect(log.findLastIndex((call) => call.startsWith('fillRect('))).toBeLessThan(lastLip);
  });

  it('draws nothing in a hollow but what hangs into it, and closes its ground round it', () => {
    const { draws } = lay({ hollows: [hollow] });
    const isIn = ([, , , , , x, y]) => x >= 96 && x < 208 && y >= hollow.bottom && y < 216;

    expect(new Set(draws.filter(isIn).map(([name]) => name))).toEqual(new Set());
    expect(at(draws, 'kit', 88, 168)).toEqual([['kit', 120, 32, 8, 8, 88, 168]]);
    expect(at(draws, 'kit', 208, 168)[0].slice(1, 3)).toEqual([0, 32]);
    expect(at(draws, 'kit', 96, hollow.bottom - 8)[0][2]).toBe(72);
    expect(
      draws.some(([name, , , , , , y]) => name === 'kit-fringe' && y === hollow.bottom - 5),
    ).toBe(true);
  });

  it('hangs nothing in a bare hollow, whose crown is a picture of its own', () => {
    const { draws } = lay({ hollows: [{ ...hollow, bare: true }] });
    const laid = new Set(draws.map(([name]) => name));

    expect(laid).toContain('kit-fill');
    expect(laid).not.toContain('kit-fringe');
  });

  it('draws a block whose underside is painted (`paintedUnder`), and hangs nothing under it', () => {
    const block = { from: 272, to: 368, top: GROUND_Y - 104, bottom: GROUND_Y - 56 };
    const fringed = ({ draws }) => draws.some(([name]) => name === 'kit-fringe');
    const { draws } = lay({ masses: [{ ...block, paintedUnder: true }] });

    expect(fringed(lay({ masses: [block] }))).toBe(true);
    expect(fringed({ draws })).toBe(false);
    expect(at(draws, 'kit', 304, block.top)).toHaveLength(1);
  });

  it('shades only its own paint, so the air of a hollow stays clear', () => {
    const { log } = lay({ hollows: [hollow] });
    const atop = log.indexOf('globalCompositeOperation=source-atop');

    expect(atop).toBeGreaterThan(0);
    expect(log.findIndex((call) => call.startsWith('fillRect('))).toBeGreaterThan(atop);
  });

  it('lays the tops under a height from a look of their own, whole courses of it', () => {
    const low = { ...stripLook('low'), from: GROUND_Y - 56 };
    const { draws } = lay({}, [null, stripLook('kit', { low })]);

    expect(at(draws, 'kit', 128, top)).toHaveLength(1);
    expect(at(draws, 'kit', 128, top + 8)).toHaveLength(1);
    expect(at(draws, 'low', 288, GROUND_Y)).toHaveLength(1);
    expect(at(draws, 'kit', 288, GROUND_Y)).toHaveLength(0);
  });

  it('gives back the lips of its tops, to be laid over the shade', () => {
    const lips = [];
    drawnBy((context) => lips.push(...layStripMass(context, { layer: gridOf(terrain), looks })));

    expect(lips.find(({ cell }) => cell.x === 64).piece).toBe('lipL');
    expect(lips.find(({ cell }) => cell.x === 240).piece).toBe('lipR');
  });
});
