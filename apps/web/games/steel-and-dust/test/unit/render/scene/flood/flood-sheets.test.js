import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../../src/render/painter.js';
import {
  drawBack,
  drawBehind,
  drawBody,
  drawSurface,
} from '../../../../../src/render/scene/flood/flood-sheets.js';
import { STRIPS } from '../../../../../src/render/scene/flood/water-sheet.js';
import { drawnParts, floodArt, namesOf, sketchContext } from '../../../../support/flood-art.js';
import { rowAt, standingFlood } from '../../../../support/flood-game.js';

const art = floodArt();
const CANAL = { image: art.looks.canal.image, share: 1 };
const VILLAGE = { image: art.looks.village.image, share: 0.25 };

function coatOf({ image, share, left = 1 }, runs) {
  const pieces = runs.map((run) => ({ ...run, share, left }));

  return { image, deep: 'black', pieces, own: pieces };
}

function sheet(draw, runs, { looks = [CANAL], ...at } = {}) {
  const context = sketchContext();
  const coats = looks.map((look) => coatOf(look, runs));
  const water = draw === drawSurface ? { coats, runs } : coats;
  draw(createPainter(context), water, { main: looks[0], tick: 0, cameraX: 0, ...at });

  return context;
}

const run = (rise, more = {}) => ({
  flood: standingFlood(rise),
  from: 0,
  to: 400,
  row: rowAt(rise),
  lift: 3,
  fall: 0,
  ...more,
});

// the column of a strip that lies at the left edge of the screen
const atEdge = (context, part) => {
  const [{ at }] = drawnParts(context, part);

  return (at[0] - at[4] + 512) % 512;
};

describe('the body of the water', () => {
  it('lies with its line on the level, over silt that runs on under the screen', () => {
    const [deep, body] = sheet(drawBody, [run(8)]).drawn;
    expect(deep.name).toBe('rect');
    expect(deep.at[1]).toBeLessThanOrEqual(rowAt(8) + STRIPS.body[1]);
    expect(deep.at[1] + deep.at[3]).toBeGreaterThan(216 * 2);
    expect(body.at[5]).toBe(rowAt(8));
  });

  it('is drawn by plain blits, two at the most for each strip of a level water', () => {
    for (const tick of [0, 700, 1500]) {
      const names = namesOf(sheet(drawBody, [run(8)], { tick }));
      expect(names.filter((name) => name === 'body').length).toBeLessThanOrEqual(2);
      expect(names.length).toBeLessThanOrEqual(5);
    }
  });

  it('shows no water it has no picture of yet', () => {
    for (const draw of [drawBehind, drawBody, drawSurface, drawBack]) {
      expect(sheet(draw, [run(8)], { looks: [] }).drawn).toEqual([]);
    }
  });

  it('lays the next look over its own as it comes on, and leaves none of it behind', () => {
    const context = sheet(drawBody, [run(8)], { looks: [CANAL, VILLAGE] });
    const bodies = drawnParts(context, 'body');
    expect(new Set(bodies.map(({ name, alpha }) => `${name} ${alpha}`))).toEqual(
      new Set(['water-canal 1', 'water-village 0.25']),
    );
    expect(context.globalAlpha).toBe(1);
  });

  it('lets the lights of a look go as the next one hides it, and nothing else', () => {
    const context = sheet(drawSurface, [run(8)], { looks: [{ ...CANAL, left: 0.5 }] });
    const alphaOf = (part) => new Set(drawnParts(context, part).map(({ alpha }) => alpha));

    expect(alphaOf('glints')).toEqual(new Set([0.5]));
    expect(alphaOf('silk')).toEqual(new Set([1]));
  });
});

describe('what plays on the water', () => {
  it('drifts at paces of its own, so no two lines run side by side', () => {
    const [still, later] = [0, 400].map((tick) => sheet(drawSurface, [run(8)], { tick }));
    const silk = (context) =>
      [0, 9, 22].map((skip) => {
        const [top] = STRIPS.silk;
        const rows = STRIPS.silk[1];

        return context.drawn.find(({ at }) => at[1] >= top && (at[1] - top) % rows === skip).at[0];
      });
    const ways = silk(later).map((shift, i) => (shift - silk(still)[i] + 512) % 512);
    expect(new Set(ways).size).toBe(3);
  });

  it('leaves the sparks, the straws and the wavelets out where the water runs down', () => {
    const level = namesOf(sheet(drawSurface, [run(8)]));
    const down = namesOf(sheet(drawSurface, [run(8, { to: 6, fall: 20 })]));
    expect(level).toEqual(expect.arrayContaining(['silk', 'glints', 'things', 'wavelet']));
    expect(level).not.toContain('rush');
    expect(down).toContain('rush');
    for (const name of ['glints', 'things', 'wavelet']) {
      expect(down).not.toContain(name);
    }
  });

  it('breaks in a wave at the foot of each fall, where it goes down in falls', () => {
    const floods = [
      standingFlood(12, { to: 200, joined: { after: true } }),
      standingFlood(-12, { zone: 1, from: 200, joined: { before: true } }),
    ];
    const falling = run(8, { flood: floods[0], fall: 20, stands: true });
    const context = sheet(drawSurface, [falling], { art, floods });
    expect(drawnParts(context, 'rush')).toEqual([]);
    expect(drawnParts(context, 'standing').map(({ at }) => at[1])).toEqual([0, 0, 0]);

    const still = sheet(drawSurface, [run(8)], { art, floods });
    expect(drawnParts(still, 'standing')).toEqual([]);
  });

  it('races where a torrent runs, coming up out of calm water at its ends', () => {
    const flood = standingFlood(8, { rushes: [{ from: 100, to: 300, rightward: false }] });
    const waves = drawnParts(sheet(drawSurface, [run(8, { flood })]), 'rush');
    expect(waves.find(({ at }) => at[4] === 100).alpha).toBeLessThan(0.2);
    expect(waves.some(({ alpha }) => alpha === 1)).toBe(true);
    expect(Math.min(...waves.map(({ at }) => at[4]))).toBe(100);
    expect(Math.max(...waves.map(({ at }) => at[4] + at[6]))).toBe(300);
  });
});

describe('the water behind', () => {
  it('stands a little over the line before the road, so what is in it stands between them', () => {
    const [strip] = drawnParts(sheet(drawBehind, [run(8)]), 'behind');
    expect(strip.at[5]).toBe(rowAt(8) - 3);
  });

  it('lies higher still far off, and follows the road at its own pace', () => {
    const [strip] = sheet(drawBack, [run(8)]).drawn;
    expect(strip.at[5]).toBeLessThan(rowAt(8) - 3);
    expect(strip.at[5] + strip.at[7]).toBeGreaterThan(rowAt(8) - 3);
    expect(atEdge(sheet(drawBack, [run(8)], { cameraX: 100 }), 'back')).toBe(45);
  });
});
