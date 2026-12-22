import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { autoLayer } from '../../../../src/render/tiles/auto-grid.js';
import { drawAutoGround } from '../../../../src/render/tiles/auto-ground.js';
import { buildTerrain } from '../../../support/terrain-game.js';

// a bank 32 high between x 64 and 128
const terrain = buildTerrain({
  ground: [
    [64, 0],
    [64, 32],
    [128, 32],
    [128, 0],
  ],
});
const top = GROUND_Y - 32;
const kit = { name: 'kit' };

function lay({
  shading,
  masses,
  hollows,
  oddStones = false,
  edgePieces = false,
  ground = terrain,
} = {}) {
  const calls = [];
  const context = {
    drawImage: (atlas, ...args) => calls.push(['image', atlas.name, ...args]),
    fillRect: (...args) => calls.push(['shade', context.globalAlpha, ...args]),
  };
  const layer = autoLayer(ground, { fromColumn: 2, toColumn: 10, height: 216, masses, hollows });

  drawAutoGround(context, {
    layer,
    terrain: ground,
    atlases: [null, { image: kit, oddStones, edgePieces }],
    shading,
  });

  return calls;
}

// what was drawn at x, y: [source x, source y, width, height] of each draw there
const drawnAt = (calls, x, y) =>
  calls
    .filter((call) => call[0] === 'image' && call[6] === x && call[7] === y)
    .map((call) => call.slice(2, 6));

describe('autotiled ground', () => {
  const calls = lay();

  it("lays a top's corners from its corner pieces, each side by its own drop", () => {
    expect(drawnAt(calls, 64, top)).toEqual([[0, 16, 8, 8]]);
    expect(drawnAt(calls, 64, top + 8)).toEqual([[0, 24, 8, 8]]);
    expect(drawnAt(calls, 72, top)[0].slice(1)).toEqual([16, 8, 8]);
    expect(drawnAt(calls, 120, top)).toEqual([[88, 16, 8, 8]]);
  });

  it('pastes the inner corner as a quarter where the low ground meets the foot of a face', () => {
    const foot = drawnAt(calls, 112, GROUND_Y).concat(drawnAt(calls, 120, GROUND_Y));

    expect(foot).toHaveLength(2);
    expect(foot[1]).toEqual([56, 32, 8, 8]);
    expect(drawnAt(calls, 64, GROUND_Y)).toEqual([[32, 32, 8, 8]]);
  });

  it('stands the lips on the tops, drawn after every block', () => {
    const lips = calls.filter((call) => call[7] === top - 16);
    const lastBlock = calls.findLastIndex((call) => call[5] === 8);

    expect(lips.map((call) => call[3])).toEqual([0, 0, 0, 0]);
    expect(lips.map((call) => call[6])).toEqual([64, 80, 96, 112]);
    expect(calls.indexOf(lips[0])).toBeGreaterThan(lastBlock);
    expect(drawnAt(calls, 64, top - 16)).toEqual([[0, 0, 16, 16]]);
    expect(drawnAt(calls, 112, top - 16)).toEqual([[80, 0, 16, 16]]);
  });

  it('eases the ground into shade with depth, softly down a column and across its neighbours', () => {
    const shading = { depthShade: 0.16, depthMax: 0.32, color: 'shade' };

    const shades = lay({ shading }).filter((call) => call[0] === 'shade');
    const at = (x) => shades.filter((call) => call[2] === x);
    const alphas = at(64).map((call) => call[1]);
    const darkest = Math.max(...shades.map((call) => call[1]));

    expect(darkest).toBeGreaterThan(0.1);
    expect(darkest).toBeLessThanOrEqual(0.32);
    expect(alphas).toEqual([...alphas].sort((lighter, darker) => lighter - darker));
    expect(alphas.slice(1).every((alpha, i) => alpha - alphas[i] < 0.02)).toBe(true);
    expect(at(64)[0][3]).toBeGreaterThan(top + 24);

    const alphaAt = (x, y) => at(x).findLast((call) => call[3] <= y)?.[1] ?? 0;
    expect(Math.abs(alphaAt(64, 200) - alphaAt(48, 200))).toBeLessThan(0.1);
  });

  it('lays a ledge standing free of the ground from its caps', () => {
    const ledge = { from: 32, to: 80, top: 88, bottom: 104 };

    const laid = lay({ masses: [ledge] });

    expect(drawnAt(laid, 32, 88)).toEqual([[0, 80, 16, 8]]);
    expect(drawnAt(laid, 48, 96).map(([, sy, , height]) => [sy, height])).toEqual([[88, 8]]);
    expect(drawnAt(laid, 64, 88)).toEqual([[80, 80, 16, 8]]);
  });

  it('lays about one fill in six from the odd stones of a kit that has them', () => {
    const odd = (laid) => laid.filter((call) => call[0] === 'image' && call[3] >= 128);
    const fills = lay().filter((call) => call[3] === 48 || call[3] === 56);

    expect(odd(lay())).toEqual([]);
    expect(odd(lay({ oddStones: true })).length).toBeGreaterThan(fills.length / 14);
    expect(odd(lay({ oddStones: true })).length).toBeLessThan(fills.length / 3);
  });

  it('lays the top over a drop of half a block from its riser, once the kit has its edge rows', () => {
    const tread = buildTerrain({
      ground: [
        [64, 0],
        [64, 8],
        [128, 8],
        [128, 0],
      ],
    });
    const riser = (edgePieces) =>
      drawnAt(lay({ ground: tread, edgePieces }), 64, GROUND_Y - 8).map(([, sy]) => sy);

    expect(riser(true)).toEqual([160]);
    expect(riser(false)).toEqual([16]);
  });

  it('ends its shade with its ground where a hollow opens under it', () => {
    const hollows = [{ from: 64, to: 96, bottom: 200, floor: 240 }];
    const shading = { depthShade: 0.16, depthMax: 0.32, color: 'shade' };
    const deepest = (x, spec) =>
      Math.max(
        ...lay({ shading, ...spec })
          .filter((call) => call[0] === 'shade' && call[2] === x)
          .map((call) => call[3] + call[5]),
      );

    expect(deepest(64, { hollows })).toBe(200);
    expect(deepest(96, { hollows })).toBe(216);
    expect(deepest(64)).toBe(216);
  });
});
