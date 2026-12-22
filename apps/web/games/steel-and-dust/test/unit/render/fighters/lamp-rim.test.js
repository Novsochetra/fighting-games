import { beforeEach, describe, expect, it, vi } from 'vitest';
import { BOAT_DECK_Y, BOAT_KINDS } from '../../../../src/data/boats.js';
import { drawEnemyFrame } from '../../../../src/render/fighters/enemy-sprites.js';
import { drawLampRims, lampsAlight, rimBy } from '../../../../src/render/fighters/lamp-rim.js';
import { createPainter } from '../../../../src/render/painter.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { createPlayingGame } from '../../../support/test-game.js';

vi.mock('../../../../src/render/fighters/enemy-sprites.js', () => ({
  drawEnemyFrame: vi.fn(),
  spriteSize: () => 1,
}));
vi.mock('../../../../src/render/fighters/enemy-sheets.js', () => ({ enemySheetReady: () => true }));

const { deckLeft, topY, lights, dusk } = BOAT_KINDS.pdFerry;
const [none, all] = dusk.toGo;
const MOORING = 1000;
const ferryWith = (toGo) => ({
  kind: 'pdFerry',
  x: MOORING - toGo,
  y: BOAT_DECK_Y,
  mooring: MOORING,
});

describe("the lamp's edge of light on whoever fights by it", () => {
  it('burns only on a boat the storm has taken, where her picture has the lamp', () => {
    const boat = ferryWith(all);

    expect(lampsAlight([ferryWith(none + 10), { kind: 'longboat', x: 0, y: 0 }])).toEqual([]);
    expect(lampsAlight([boat])).toEqual([
      { x: boat.x - deckLeft + lights[0][0], y: boat.y - topY + lights[0][1], share: 1 },
    ]);
  });

  it('lies on the side the lamp is on, weaker further off and none beyond its reach', () => {
    const lamp = { x: 100, y: 147, share: 1 };
    const [near, off, beyond] = [120, 150, 220].map((x) => rimBy({ x, y: BOAT_DECK_Y }, lamp));

    expect(near.side).toBe(-1);
    expect(rimBy({ x: 80, y: BOAT_DECK_Y }, lamp).side).toBe(1);
    expect(near.alpha).toBeGreaterThan(off.alpha);
    expect(off.alpha).toBeGreaterThan(0);
    expect(beyond.alpha).toBe(0);
  });

  describe('drawn', () => {
    const boat = ferryWith(all);
    const [lamp] = lampsAlight([boat]);

    beforeEach(() => vi.mocked(drawEnemyFrame).mockClear());

    const raiderBy = (away) =>
      spawnRaiderAt(createPlayingGame(), 'knife', { x: lamp.x + away, y: BOAT_DECK_Y });

    function drawRims(fighters) {
      const painter = createPainter(createRecordingContext(null).context);
      drawLampRims(painter, { game: { boats: [boat], fighters, tickCount: 0 }, view: {} });
    }

    it("is a raider's own shape a pixel out toward the lamp, and nobody's far from it", () => {
      const by = raiderBy(20);
      drawRims([by, raiderBy(300)]);

      expect(drawEnemyFrame).toHaveBeenCalledTimes(1);
      expect(drawEnemyFrame.mock.calls[0][2]).toMatchObject({ x: by.x - 1, y: by.y });
    });

    it('goes out with a fallen raider as he blinks out', () => {
      const fallen = Object.assign(raiderBy(20), { state: 'ko', airborne: false });
      drawRims([{ ...fallen, stateTime: 36 }]);
      expect(drawEnemyFrame).not.toHaveBeenCalled();

      drawRims([{ ...fallen, stateTime: 40 }]);
      drawRims([{ ...fallen, stateTime: 32 }]);
      expect(drawEnemyFrame).toHaveBeenCalledTimes(2);
    });
  });
});
