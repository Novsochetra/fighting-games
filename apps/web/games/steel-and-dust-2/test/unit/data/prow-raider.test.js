import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { crackStrip, WEAR } from '../../../src/data/enemies/board-wear.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { PROW_RAIDERS } from '../../../src/data/enemies/types/prow-raiders.js';
import { GEAR_PIECES } from '../../../src/data/gear-pieces.js';
import { lowestRow, readSheet } from '../../support/sheet-cells.js';

const { prow: TYPE } = PROW_RAIDERS;
const { sprite, image, cellOf } = readSheet('prow');
// how far over the feet line a frame's lowest pixel may lie: in the air after a blow, or a board
// turning over on its own
const LIFTED = { loose: 30, oar: 20, halfHigh: 14, halfLow: 14, hop: 8, rush: 12 };
// how far under it: his paddle lies nearer to us than he sits
const UNDER = { getup: 4, 'bare-getup': 4, ko: 1, 'bare-ko': 1 };
// the strips of cracks are drawn over his own rows; all the others are him
const isCracks = (strip) => WEAR.some(({ stage }) => strip.startsWith(crackStrip(stage, '')));
const OWN = Object.keys(sprite.strips).filter((strip) => !isCracks(strip));
const CRACKED = OWN.filter((strip) => sprite.strips[crackStrip(WEAR[0].stage, strip)]);
// frames with no cracks: no picture of a worn board is bent to how he lifts it aslant, and one shows
// the board's back
const UNWORN = ['getup 3', 'loose 4'];
const framesOf = OWN.flatMap((strip) =>
  Array.from({ length: sprite.strips[strip].frames }, (_, frame) => ({ strip, frame })),
);

function paintedAt({ left, top, width, height }, wanted) {
  const found = [];
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      if (image.alpha(left + x, top + y) > 0 && wanted(left + x, top + y)) {
        found.push({ x, y });
      }
    }
  }

  return found;
}

// how far ahead of the feet a frame is painted between two heights over them, in world pixels
function reachOf(cell, [low, high] = [0, sprite.feetY]) {
  const ahead = paintedAt(cell, () => true)
    .filter(({ y }) => y >= sprite.feetY - high && y <= sprite.feetY - low)
    .map(({ x }) => x + 1 - sprite.feetX);

  return Math.max(...ahead) / RENDER_SCALE;
}

// how much of the board a frame shows, in sheet pixels of its teal, which nothing else of his has
function boardShown(strip, frame) {
  const isTeal = ([red, green, blue]) => green > red + 12 && blue > red;

  return paintedAt(cellOf(strip, frame), (x, y) => isTeal([...image.rgb(x, y)])).length;
}

describe("the Prow Bearer's sheet", () => {
  it('stands him on his feet line, whole inside each frame', () => {
    for (const { strip, frame } of framesOf) {
      const cell = cellOf(strip, frame);
      const over = sprite.feetY - lowestRow(image, cell);
      const atEdge = paintedAt(cell, () => true).some(
        ({ x, y }) => x === 0 || y === 0 || x === cell.width - 1 || y === cell.height - 1,
      );

      expect(atEdge, `${strip} ${frame}`).toBe(false);
      expect(over, `${strip} ${frame}`).toBeGreaterThanOrEqual(-(UNDER[strip] ?? 0));
      expect(over, `${strip} ${frame}`).toBeLessThanOrEqual(LIFTED[strip] ?? 0);
    }
  });

  it('tells the game how far each drawing of what he drops reaches down', () => {
    for (const [strip, { hub, lows, spin }] of Object.entries(GEAR_PIECES)) {
      const turned = new Set(spin.map(([frame]) => frame));
      for (const frame of turned) {
        const over = (sprite.feetY - lowestRow(image, cellOf(strip, frame))) / RENDER_SCALE;

        expect(Math.abs(hub - over - lows[frame]), `${strip} ${frame}`).toBeLessThanOrEqual(1);
      }
    }
  });

  it('is drawn in hard edges and forty colors', () => {
    const colors = new Set();
    const alphas = new Set();
    for (let y = 0; y < image.height; y++) {
      for (let x = 0; x < image.width; x++) {
        alphas.add(image.alpha(x, y));
        if (image.alpha(x, y)) {
          colors.add(image.rgb(x, y).join());
        }
      }
    }

    expect([...alphas].sort()).toEqual([0, 255]);
    expect(colors.size).toBeLessThanOrEqual(40);
  });

  it('holds one board before him, whole, wherever he stands behind it', () => {
    const whole = boardShown('idle', 0);
    const guarding = [
      ...[1, 2, 3].map((frame) => boardShown('idle', frame)),
      ...[1, 2, 3, 5, 6, 7].map((frame) => boardShown('walk', frame)),
      ...[3, 4, 5, 6, 7].map((frame) => boardShown('worn-rush', frame)),
    ];

    expect(whole).toBeGreaterThan(150);
    // all that ever covers it is the foot he steps out with
    expect(Math.min(...guarding)).toBeGreaterThan(whole - 6);
    expect(Math.max(...guarding)).toBeLessThan(whole + 6);
  });

  it('leans on his board as he runs, and lifts its end off the ground at each stride', () => {
    const { steps, drags } = ENEMY_MOVES.prowRush.drives;
    const { frameAt, frameOrder } = ENEMY_MOVES.prowRush;
    const shownAt = (tick) =>
      frameOrder[frameAt.findIndex((_, i) => tick < (frameAt[i + 1] ?? 999))];
    // the lowest pixel of all that lies ahead of his foremost foot: the end of the board
    const boardEnd = (frame) => {
      const cell = cellOf('rush', frame);
      const ahead = paintedAt(cell, () => true).filter(({ x }) => x > sprite.feetX + 28);

      return sprite.feetY - Math.max(...ahead.map(({ y }) => y));
    };

    for (const tick of drags.flatMap(([from, until]) => [from, until - 1])) {
      expect(boardEnd(shownAt(tick)), `tick ${tick}`).toBeLessThanOrEqual(1);
    }

    const lifted = [4, 6, 7].map(boardEnd);
    expect(Math.min(...lifted)).toBeGreaterThan(1);
    expect(steps.map(shownAt)).toEqual([4, 3, 4]);
  });

  it('has nothing of the board on him once it has broken', () => {
    const { strips } = sprite.looks.bare;
    for (const { drawn, frames } of Object.values(strips).filter(({ drawn: name }) => name)) {
      for (let frame = 0; frame < frames; frame++) {
        expect(boardShown(drawn, frame), `${drawn} ${frame}`).toBeLessThan(12);
      }
    }
  });

  it('plays his swing without it on the same ticks', () => {
    expect(sprite.strips['bare-attack']).toMatchObject({
      frames: sprite.strips.attack.frames,
      strike: sprite.strips.attack.strike,
    });
  });
});

describe("the cracks of the Prow Bearer's board", () => {
  it('have a row for each that shows its face, frame for frame, at every stage', () => {
    expect(CRACKED).toEqual(
      expect.arrayContaining(['idle', 'walk', 'attack', 'worn-rush', 'loose']),
    );
    for (const { stage } of WEAR) {
      for (const strip of CRACKED) {
        const cracks = sprite.strips[crackStrip(stage, strip)];

        expect(cracks.frames, `${stage} ${strip}`).toBe(sprite.strips[strip].frames);
      }
    }
  });

  it('show in every frame that shows its face, but as he lifts it aslant', () => {
    const facing = framesOf.filter(
      ({ strip, frame }) => CRACKED.includes(strip) && !UNWORN.includes(`${strip} ${frame}`),
    );

    for (const { stage } of WEAR) {
      for (const { strip, frame } of facing) {
        const cracks = paintedAt(cellOf(crackStrip(stage, strip), frame), () => true);

        expect(cracks.length, `${stage} ${strip} ${frame}`).toBeGreaterThan(8);
      }
    }
  });
});

describe("the Prow Bearer's blows", () => {
  it('strike no further with the paddle than it is drawn to reach', () => {
    const [ahead, top, width, height] = ENEMY_MOVES[TYPE.attackMove].hitbox;
    const heights = [-(top + height), -top].map((up) => Math.round(up * TYPE.scale * RENDER_SCALE));
    const struck = (ahead + width) * TYPE.scale;
    for (const strip of ['attack', 'bare-attack']) {
      const reach = reachOf(cellOf(strip, sprite.strips.attack.strike), heights);

      expect(struck).toBeLessThanOrEqual(reach + 3);
      expect(struck).toBeGreaterThan(reach - 6);
    }

    expect(TYPE.range + 4).toBeLessThanOrEqual(struck + 6);
  });

  it('charge no further ahead of him than the board is drawn', () => {
    const [ahead, , width] = ENEMY_MOVES.prowRush.hitbox;
    const reach = reachOf(cellOf('rush', 5));

    expect((ahead + width) * TYPE.scale).toBeLessThanOrEqual(reach + 3);
  });

  it('are timed on strips of the sheet, and he pushes off, flies and lands', () => {
    const swing = ENEMY_MOVES.prowSwing;

    expect(swing.frameAt).toHaveLength(sprite.strips.attack.frames);
    expect(swing.frameAt[sprite.strips.attack.strike]).toBe(swing.startup);

    const rush = ENEMY_MOVES.prowRush;
    expect(rush.frameOrder).toHaveLength(rush.frameAt.length);
    expect(Math.max(...rush.frameOrder)).toBe(sprite.strips[rush.strip].frames - 1);
    expect(rush.frameAt).toContain(rush.startup);
    expect(rush.frameAt).toContain(rush.startup + rush.active);
    expect(sprite.strips[TYPE.airStrip].frames).toBe(3);
  });

  it('give a fair tell: both wind up for half a second or more', () => {
    expect(ENEMY_TYPES.prow).toBe(TYPE);
    expect(ENEMY_MOVES[TYPE.attackMove].startup).toBeGreaterThanOrEqual(30);
    expect(ENEMY_MOVES[TYPE.lungeMove].startup).toBeGreaterThanOrEqual(30);
  });
});
