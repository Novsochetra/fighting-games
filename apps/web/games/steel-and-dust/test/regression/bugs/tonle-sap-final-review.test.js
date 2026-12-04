import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME = join(import.meta.dirname, '../../..');
const lakeSprite = (file) => readPngAlpha(join(GAME, 'assets/sprites/lake', file));
const strip = (name) => readPngAlpha(join(GAME, 'assets/backdrops/tonle-sap', `${name}.png`));

// how far a lamp's glow reaches round its light
const GLOW = 16;

describe('the Tonle Sap stage, as the last Fable review found it', () => {
  it("raises no skull pole at the pool's left end, where it slid behind the forest pier", () => {
    const pool = strip('pool-near');
    for (let x = 0; x < 60; x++) {
      for (let y = 0; y < pool.height; y++) {
        expect(pool.alpha(x, y), `${x},${y}`).toBe(0);
      }
    }
  });

  it("takes out the village front's naga prow, of which only a crest showed over the screen's bottom", () => {
    const front = strip('village-front');
    for (let x = 88; x < 144; x++) {
      for (let y = 0; y < front.height; y++) {
        expect(front.alpha(x, y), `${x},${y}`).toBe(0);
      }
    }
  });

  it("burns the raft's left lantern whole inside the boss arena, its glow uncut", () => {
    const { anchorX, lights } = LAKE_SPRITES.poolRaft;
    const onScreen = lights.map(([x]) => x - anchorX + VIEW_WIDTH / 2);

    expect(Math.min(...onScreen)).toBeGreaterThanOrEqual(GLOW);
    expect(Math.max(...onScreen)).toBeLessThanOrEqual(VIEW_WIDTH - GLOW);
  });

  it("lights the raft's lanterns on their glass", () => {
    const raft = lakeSprite(LAKE_SPRITES.poolRaft.file);
    for (const [x, y] of LAKE_SPRITES.poolRaft.lights) {
      const [red, , blue] = raft.rgb(x, y);

      expect(raft.alpha(x, y) > 0 && red - blue > 90, `${x},${y}`).toBe(true);
    }
  });

  it("closes the hole the key left in the market hut's window", () => {
    const pier = lakeSprite('pier-market.png');
    for (let x = 28; x < 32; x++) {
      for (let y = 42; y < 46; y++) {
        expect(pier.alpha(x, y), `${x},${y}`).toBeGreaterThan(0);
      }
    }
  });

  it('leaves no keying crumbs on the posts, the forest pier or the blast', () => {
    for (const [art, [x, y]] of [
      [strip('lake-posts'), [597, 192]],
      [lakeSprite('pier-forest.png'), [58, 147]],
      [lakeSprite('blast.png'), [303, 32]],
    ]) {
      expect(art.alpha(x, y), `${x},${y}`).toBe(0);
    }
  });
});
