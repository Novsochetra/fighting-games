import { describe, expect, it } from 'vitest';
import { COLORS } from '../../../../src/art/colors.js';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { HERO_ATLAS } from '../../../../src/data/hero-atlas/index.js';
import { PIXEL } from '../../../../src/render/fx/fine-pixels.js';
import { drawHeroFighter } from '../../../../src/render/fighters/hero-fighter.js';
import { drawStruckHero } from '../../../../src/render/fighters/hero-struck.js';
import { createTintCache } from '../../../../src/render/fighters/tint.js';
import { heroAnimation } from '../../../../src/sim/hero-animation.js';
import { atTheIsland } from '../../../support/false-naga-game.js';
import { RecordingCanvas } from '../../../support/recording-canvas.js';
import { recordingPainter } from '../fx/fx-recorder.js';

const canvasOf = (width, height) => Object.assign(new RecordingCanvas(), { width, height });

// his own drawing is a picture of the strip, and one all of one colour a copy of it
function drawnStruck(rim) {
  const { game } = atTheIsland();
  const fighter = Object.assign(game.player, { flashTime: 4, afterimages: [] });

  const [name] = heroAnimation(fighter);
  const [heroId, pieces] = Object.entries(HERO_ATLAS)[0];
  const images = { [name]: { recordingId: () => 'himself' } };
  const sheet = {
    ready: true,
    heroId,
    pieces,
    images,
    tints: createTintCache(canvasOf),
    theme: {},
  };

  const { painter, log } = recordingPainter();
  drawHeroFighter(painter, { sheet, fighter, shakeX: 0, tickCount: 0, rim });

  return log
    .filter((call) => call.startsWith('drawImage('))
    .map((call) => (call.includes('himself') ? 'himself' : 'copy'));
}

describe('a hero lit up by a blow', () => {
  it('is all white for a moment', () => {
    expect(drawnStruck(null)).toEqual(['copy']);
  });

  it('keeps his own colours in a line of light where all round him is white water', () => {
    expect(drawnStruck('white')).toEqual(['copy', 'copy', 'copy', 'copy', 'himself']);
  });
});

function struck(tint) {
  const copies = [];
  const spots = [];
  const tints = createTintCache((width, height) => {
    const canvas = Object.assign(new RecordingCanvas(), { width, height });
    copies.push(canvas);

    return canvas;
  });
  const context = {
    save() {},
    restore() {},
    scale() {},
    translate: (x, y) => spots.push([x, y]),
    drawImage: (image) => spots.at(-1).push(copies.indexOf(image)),
  };
  const sheet = {
    pieces: { idle: [80, [[0, 0, 10, 10, 5, 5]]] },
    images: { idle: { recordingId: () => 'img(idle.png)' } },
    tints,
    ready: true,
  };
  drawStruckHero({ context }, sheet, { frame: ['idle', 0], row: 0, x: 50, y: 60, facing: 1, tint });

  return { spots, logs: copies.map(({ recording }) => recording.log) };
}

describe('a Shade who is struck', () => {
  it('is raised out of the dark inside a dark line, instead of one flat white shape', () => {
    const { spots, logs } = struck(COLORS.white);

    expect(spots.slice(0, 4)).toEqual([
      [50 - PIXEL, 60, 0],
      [50 + PIXEL, 60, 0],
      [50, 60 - PIXEL, 0],
      [50, 60 + PIXEL, 0],
    ]);
    expect(spots.slice(4)).toEqual([[50, 60, 1]]);
    expect(logs[0]).toContain(`fillStyle=${FX_COLORS.shadeLine}`);
    expect(logs[1]).toContain('globalCompositeOperation=lighter');
    expect(logs[1]).toContain(`fillStyle=${FX_COLORS.shadeWhite}`);
  });

  it('is raised in gold where his armour took the blow', () => {
    expect(struck(COLORS.gold).logs[1]).toContain(`fillStyle=${FX_COLORS.shadeGold}`);
  });
});
