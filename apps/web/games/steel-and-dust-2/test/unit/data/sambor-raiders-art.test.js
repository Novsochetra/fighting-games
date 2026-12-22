import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { TEMPLE_RAIDERS } from '../../../src/data/enemies/types/temple-raiders.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { timelineFrame } from '../../../src/sim/enemy-animation.js';
import { BRICK } from '../../../src/sim/hazards/bricks.js';
import { FIG } from '../../../src/sim/hazards/fig-fruit.js';
import { pngSize } from '../../support/png-size.js';
import { lowestRow, readSheet } from '../../support/sheet-cells.js';

const GAME = new URL('../../../', import.meta.url);
// the Fig Monkey wears Phnom Kulen's macaque sheet, held to its own rules in kulen-art.test.js
const RAIDERS = Object.keys(TEMPLE_RAIDERS).filter((kind) => kind !== 'figMonkey');

function framesOf({ sprite, cellOf }) {
  return Object.entries(sprite.strips).flatMap(([strip, { frames }]) =>
    Array.from({ length: frames }, (_, frame) => ({
      name: `${strip} ${frame}`,
      cell: cellOf(strip, frame),
    })),
  );
}

function onEdge(image, { left, top, width, height }) {
  const across = Array.from({ length: width }, (_, x) => [x, 0]);
  const down = Array.from({ length: height }, (_, y) => [
    [0, y],
    [width - 1, y],
  ]).flat();

  return [...across, ...down].filter(([x, y]) => image.alpha(left + x, top + y) > 0).length;
}

function colorsOf(image) {
  const colors = new Set();
  let soft = 0;
  for (let y = 0; y < image.height; y++) {
    for (let x = 0; x < image.width; x++) {
      const alpha = image.alpha(x, y);
      soft += alpha > 0 && alpha < 255 ? 1 : 0;
      if (alpha) {
        colors.add(image.rgb(x, y).join());
      }
    }
  }

  return { colors: colors.size, soft };
}

function drawnAt({ sprite, image, cellOf }, { strip, frame, point }) {
  const { left, top } = cellOf(strip, frame);
  const x = left + sprite.feetX + Math.round(point.ahead * RENDER_SCALE);
  const y = top + sprite.feetY - Math.round(point.up * RENDER_SCALE);
  const near = [-2, -1, 0, 1, 2];

  return near.some((dx) => near.some((dy) => image.alpha(x + dx, y + dy) > 0));
}

describe("the sheets of Sambor Prei Kuk's raiders", () => {
  it.each(RAIDERS)('stand the %s on its feet line, whole inside each frame', (kind) => {
    const sheet = readSheet(TEMPLE_RAIDERS[kind].sprite);
    for (const { name, cell } of framesOf(sheet)) {
      expect(lowestRow(sheet.image, cell), name).toBe(sheet.sprite.feetY);
      expect(onEdge(sheet.image, cell), name).toBe(0);
    }
  });

  it.each(RAIDERS)('draw the %s in one small palette of hard-edged pixels', (kind) => {
    const { colors, soft } = colorsOf(readSheet(TEMPLE_RAIDERS[kind].sprite).image);
    expect(colors).toBeLessThanOrEqual(32);
    expect(soft).toBe(0);
  });

  it('let a brick go from the hand that throws it', () => {
    const { bricks } = ENEMY_MOVES.brickThrow;
    const sheet = readSheet('hodman');
    for (const time of bricks) {
      expect(timelineFrame(ENEMY_MOVES.brickThrow, time)).toBe(4);
    }

    expect(drawnAt(sheet, { strip: 'attack', frame: 4, point: BRICK.release })).toBe(true);
  });

  it('let a fig go from the hand of the monkey that throws it', () => {
    const { figs } = ENEMY_MOVES.figToss;
    for (const time of figs) {
      expect(timelineFrame(ENEMY_MOVES.figToss, time)).toBe(3);
    }

    const release = { strip: 'attack', frame: 3, point: FIG.release };
    expect(drawnAt(readSheet('macaque'), release)).toBe(true);
  });

  it('run the rope out of the hands that hold it', () => {
    const sheet = readSheet('hauler');
    for (const [frame, point] of Object.entries(TEMPLE_RAIDERS.hauler.hook.fist)) {
      expect(drawnAt(sheet, { strip: 'throw', frame: Number(frame), point }), frame).toBe(true);
    }
  });

  it('come with strips of what they throw, each as big as its table says', () => {
    for (const name of ['brick', 'brickShards', 'figFruit', 'figPulp', 'rope', 'grapple']) {
      const { frameWidth, frameHeight, frames } = FX_SPRITES[name];
      const size = pngSize(new URL(`assets/sprites/fx/${name}.png`, GAME));
      expect(size, name).toEqual({ width: frameWidth * frames, height: frameHeight });
    }
  });
});
