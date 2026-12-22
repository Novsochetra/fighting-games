import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { LAKE_LIFE } from '../../../src/data/lake-life.js';
import { createPainter } from '../../../src/render/painter.js';
import { drawLakeLife } from '../../../src/render/scene/lake-life.js';
import { loadLakeSprites } from '../../../src/render/scene/lake-sprites.js';
import { fishLeapX } from '../../../src/sim/hazards/fish-leaps.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { FakeImage } from '../../support/fake-image.js';
import { createChaseGame } from '../../support/lake-game.js';
import { createRecordingContext } from '../../support/recording-canvas.js';
import { runTicks } from '../../support/test-game.js';

// long enough for the convoy to sail the lake to the far pier
const CHASE_TICKS = 4000;
const RAID_EVERY = 240;
const FISH_HALF_WIDTH = 13;
// the piers' art reaches this far out over the lake's ends
const PIER_OVERHANG = 20;
const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });

// where a leaping fish is drawn: the spot it is moved to when turned round, else where its frame
// lands on the canvas
function fishX(game) {
  const { context, log } = createRecordingContext(null);
  drawLakeLife(createPainter(context), { game, sheets, cameraX: game.camera.x });
  const fish = log.findIndex((call) => call.includes('fish.png'));
  if (fish < 0) {
    return null;
  }

  const turned = log[fish - 1] === 'scale(-1,1)';
  const place = turned ? log[fish - 2].slice('translate('.length) : log[fish].split(',')[5];

  return Number.parseFloat(place);
}

function sailTheChase(game, eachTick) {
  for (let tick = 0; tick < CHASE_TICKS; tick++) {
    game.player.hp = game.player.maxHp;
    runTicks(game, 1);
    eachTick(tick);
  }
}

// a raiders' boat launched once a fish is in the air races past in front of it, as every boat is
// drawn over the lake beyond it: a leap can only keep clear of the boats on the water as it starts
function fishClearOf(game, x) {
  const lake = game.terrain.water.find((span) => span.lake && span.from <= x && x <= span.to);
  const [left, right] = [x - FISH_HALF_WIDTH, x + FISH_HALF_WIDTH];
  const leapStart = game.fishLeap.period * LAKE_LIFE.leapEvery;
  const afloat = game.boats.filter((boat) => !(boat.launchedAt >= leapStart));
  const underBoat = afloat.some((boat) => {
    const stern = boat.raiders ? 0 : BOAT_KINDS[boat.kind].deckLeft;

    return boat.x - stern < right && left < boat.x + boat.width;
  });

  return left - PIER_OVERHANG >= lake.from && right + PIER_OVERHANG <= lake.to && !underBoat;
}

describe("the lake's leaping fish, as the last Fable reviews found them", () => {
  it('keeps every leaping fish beside its hull all through the chase, never jumping mid-leap', () => {
    const { game } = createChaseGame();
    const leaps = new Map();
    sailTheChase(game, () => {
      const x = fishX(game);
      if (x !== null) {
        const period = Math.floor(game.tickCount / LAKE_LIFE.leapEvery);
        leaps.set(period, [...(leaps.get(period) ?? []), x]);
      }
    });

    expect(leaps.size).toBeGreaterThan(5);
    for (const [period, spots] of leaps) {
      const steps = spots.slice(1).map((x, i) => Math.abs(x - spots[i]));
      expect(Math.max(0, ...steps), `${period}`).toBeLessThan(2);
    }
  });

  it("leaps every fish clear of the piers' posts, the sterns and every raiders' boat in a raided chase", () => {
    const { game } = createChaseGame();
    const spots = [];
    sailTheChase(game, (tick) => {
      if (tick % RAID_EVERY === 0) {
        const afloat = new Set(game.boats);
        launchRaiderBoat(game, { kind: 'knife', side: tick % (RAID_EVERY * 2) ? 1 : -1 });
        game.boats
          .filter((boat) => !afloat.has(boat))
          .forEach((boat) => Object.assign(boat, { launchedAt: game.tickCount }));
      }

      if (fishX(game) !== null) {
        const x = fishLeapX(game, game.fishLeap);
        spots.push([`${game.tickCount}: ${x}`, fishClearOf(game, x)]);
      }
    });

    expect(spots.length).toBeGreaterThan(50);
    for (const [where, clear] of spots) {
      expect(clear, where).toBe(true);
    }
  });
});
