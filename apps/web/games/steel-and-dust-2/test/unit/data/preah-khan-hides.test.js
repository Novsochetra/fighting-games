import { describe, expect, it } from 'vitest';
import { HIDE } from '../../../src/data/ambush.js';
import { PREAH_KHAN } from '../../../src/data/backdrops/preah-khan.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { drawHideTell } from '../../../src/render/scene/ambient/hide-tell.js';
import { drawPeek } from '../../../src/render/scene/cover-peek.js';
import { createCovers } from '../../../src/sim/hazards/covers.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const mission = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const pictureOf = (name) =>
  readPngAlpha(
    new URL(`../../../assets/backdrops/preah-khan/${name}.png`, import.meta.url).pathname,
  );
const pieceOf = ({ file, sink = 0 }) => ({ ready: true, image: pictureOf(file), sink });

const hides = createCovers(mission.covers, mission.zones)
  .map((cover, index) => ({ cover, name: mission.covers[index].piece }))
  .filter(({ cover }) => cover.hider);
const signed = hides.filter(({ cover }) => cover.hider.tell.peeks);

// [picture, left, top, width, height] of all that is laid, and the colours of all that is filled
function recorder() {
  const laid = [];
  const used = [];
  const context = {
    ...{ save: () => {}, restore: () => {}, beginPath: () => {}, rect: () => {}, clip: () => {} },
    fillRect: () => {},
    drawImage: (...args) => laid.push(args),
  };
  const painter = {
    context,

    use: (colour) => {
      used.push(colour);

      return painter;
    },

    rect: () => painter,
    alpha: () => painter,
  };

  return { painter, laid, used };
}

// every beat he breathes through while he waits, then every tick he gathers himself for
const beatsOf = (cover) => [
  ...Array.from({ length: 120 }, (_, tick) => ({ tick, hider: cover.hider })),
  ...Array.from({ length: HIDE.ready }, (_, tick) => ({
    tick,
    hider: { ...cover.hider, ready: tick + 1 },
  })),
];

// the lowest row of his sign with anything in it, and what is in it: his wrist, where he goes on below it
function wristOf(image) {
  const columns = Array.from({ length: image.width }, (_, x) => x);
  const paintedIn = (y) => columns.filter((x) => image.alpha(x, y));
  const row = Array.from({ length: image.height }, (_, y) => y).findLast(
    (y) => paintedIn(y).length,
  );

  return { row, columns: paintedIn(row) };
}

// whether any of it has open air right under it, once the cover is laid over the sign
function isCutOff({ cover, piece }, { sign, density, wrist, tick, hider }) {
  const spot = { x: cover.x + cover.tuft[0], top: cover.y - cover.height + cover.tuft[1] };
  const { painter, laid } = recorder();
  drawPeek(painter, { cover: { ...cover, hider }, piece, frame: sign, spot, tick, density });

  const [[, left, top], [stone, stoneLeft, stoneTop]] = laid;
  const under = top + Math.floor(wrist.row / density) + 1 - stoneTop;

  return wrist.columns.some((x) => !stone.alpha(Math.floor(left + x / density) - stoneLeft, under));
}

// how many of its pixels nothing of the cover lies over, once that is laid over the sign
function shownOver({ cover, piece }, { sign, density, tick, hider }) {
  const spot = { x: cover.x + cover.tuft[0], top: cover.y - cover.height + cover.tuft[1] };
  const { painter, laid } = recorder();
  drawPeek(painter, { cover: { ...cover, hider }, piece, frame: sign, spot, tick, density });

  const [[, left, top], [stone, stoneLeft, stoneTop]] = laid;
  const { width, height, alpha } = sign.image;
  const isCovered = (x, y) => y >= stoneTop && stone.alpha(x - stoneLeft, y - stoneTop) > 0;
  const isShown = (x, y) =>
    alpha(x, y) && !isCovered(Math.floor(left + x / density), Math.floor(top + y / density));

  return Array.from({ length: width * height }, (_, at) =>
    isShown(at % width, Math.floor(at / width)),
  ).filter(Boolean).length;
}

const { frames, density } = PREAH_KHAN.dress['tell-machete'];
const SIGNS = frames.map((file) => {
  const sign = pieceOf({ file });

  return { sign, density, wrist: wristOf(sign.image) };
});

describe('the raiders who hide on the road of Preah Khan', () => {
  // Bug: over the skin of the Outer Wall the air drew a man in a straw hat, and out leapt one in a headband.
  it('are never drawn by the air over their covers, whatever tick they gather themselves in', () => {
    expect(hides).toHaveLength(6);

    for (const { cover, name } of hides) {
      const scene = PREAH_KHAN.scenes[mission.zones[cover.claim.zone].scene];
      const airs = scene.ambient.filter(({ kind }) => kind === 'hideTell');
      expect(airs, name).toHaveLength(1);

      for (let ready = 1; ready <= HIDE.ready; ready++) {
        const { painter, used } = recorder();
        const game = {
          ...{ camera: { x: cover.x - 100 }, tickCount: ready },
          covers: [{ ...cover, hider: { ...cover.hider, ready } }],
        };
        const colors = { bird: 'straw', hat: ['straw', 'straw', 'man'] };
        drawHideTell(painter, { tick: ready, colors, game, sprites: {}, effect: airs[0] });
        expect(used, `${name}, tick ${ready}`).not.toContain('man');
      }
    }
  });

  // Bug: the new cart's hay was piled higher than its edge was measured, and lay over the whole of his sign.
  it('show what they carry over their covers at every beat', () => {
    for (const { cover, name } of signed) {
      const hide = { cover, piece: pieceOf(PREAH_KHAN.dress[name]) };
      const shown = SIGNS.flatMap((sign) =>
        beatsOf(cover).map((beat) => shownOver(hide, { ...sign, ...beat })),
      );

      expect(Math.min(...shown), name).toBeGreaterThanOrEqual(12);
    }
  });

  // Bug: beside the sloping stone of the galleries his fist hung in the open air, cut off at the wrist.
  it('hold up what they carry from behind the cover, no wrist ending in the open air', () => {
    expect(signed).toHaveLength(5);

    for (const { cover, name } of signed) {
      expect(cover.hider.tell.sprite).toBe('tell-machete');
      const hide = { cover, piece: pieceOf(PREAH_KHAN.dress[name]) };
      const bare = SIGNS.flatMap((sign) =>
        beatsOf(cover).filter((beat) => isCutOff(hide, { ...sign, ...beat })),
      );

      expect(bare, name).toEqual([]);
    }
  });
});
