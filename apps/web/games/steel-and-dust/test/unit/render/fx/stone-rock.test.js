import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { FX_SPRITES, sheetOf } from '../../../../src/data/fx-sprites.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawShard } from '../../../../src/render/fx/rock-hazards.js';
import { ROCK } from '../../../../src/sim/bosses/kulen-cues.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

function shardColors(look) {
  const { context, log } = createRecordingContext(null);
  drawShard(createPainter(context), { x: 100, y: 184, time: 0, look });

  return log.filter((call) => call.startsWith('fillStyle=')).map((call) => call.split('=')[1]);
}

describe("the Boulder Thrower's rock", () => {
  it('flies and bursts from sheets of its own grey stone, as wide and as long as the boulder', () => {
    const rock = { look: ROCK.look };

    expect(sheetOf(rock, 'boulder')).toBe('stoneBoulder');
    expect(sheetOf(rock, 'shards')).toBe('stoneShards');
    expect(FX_SPRITES.stoneBoulder).toEqual(FX_SPRITES.boulder);
    expect(FX_SPRITES.stoneShards).toEqual(FX_SPRITES.shards);
  });

  it("leaves the Colossus's boulder its own rust-brown sheets", () => {
    expect(sheetOf({ look: null }, 'boulder')).toBe('boulder');
  });

  it('breaks into grey shards, and the boulder into rust-brown ones', () => {
    expect(shardColors('stone')).toEqual([
      FX_COLORS.greyStoneDark,
      FX_COLORS.greyStone,
      FX_COLORS.greyStoneLight,
    ]);
    expect(shardColors(null)).toEqual([FX_COLORS.rockDark, FX_COLORS.rock, FX_COLORS.rockLight]);
  });
});
