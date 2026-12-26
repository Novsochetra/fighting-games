import { describe, expect, it } from 'vitest';
import { HERO_ATLAS } from '../../../../src/data/hero-atlas/index.js';
import { heroAnimation } from '../../../../src/sim/hero-animation.js';
import { drawHeroFighter } from '../../../../src/render/fighters/hero-fighter.js';
import { createTintCache } from '../../../../src/render/fighters/tint.js';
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
