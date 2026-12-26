import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { ENEMY_MOVES } from '../../../../src/data/enemies/enemy-moves.js';
import { drawDusk } from '../../../../src/render/fighters/false-naga-overload.js';
import { dryFloors } from '../../../../src/sim/hazards/false-naga-columns.js';
import { ISLAND, playMove, itIsUp } from '../../../support/false-naga-game.js';
import { falseNagaView } from '../../../support/false-naga-view.js';
import { drawnRects, recordingPainter } from '../fx/fx-recorder.js';

const FIRST = ENEMY_MOVES.overload.columns.beats[0];

function duskAt(ticks) {
  const { game, boss } = itIsUp({ at: 'middle' });
  game.player.invincible = 9999;
  playMove(game, boss, 'overload', ticks);
  const { painter, log } = recordingPainter();
  const scene = { game, fighter: boss, view: falseNagaView(), cameraX: ISLAND.left };
  drawDusk(painter, scene, () => log.push('it'));
  const shades = drawnRects(log.slice(0, log.indexOf('it')));

  return { game, boss, log, shades };
}

const over = (shades, x, y) =>
  shades.filter(
    (rect) => x >= rect.x && x < rect.x + rect.width && y >= rect.y && y < rect.y + rect.height,
  );

describe('the dusk as the False Naga overloads', () => {
  it('comes over the noon a little more each tick, every colour its own under it', () => {
    const [early, full] = [6, 40].map(duskAt);
    const [sky] = over(early.shades, ISLAND.left + 90, 20);

    expect(early.log).toContain('globalCompositeOperation=multiply');
    expect(sky.color).toBe(FX_COLORS.lakeDusk);
    expect(sky.alpha).toBeLessThan(over(full.shades, ISLAND.left + 90, 20)[0].alpha);
  });

  it('lies once on every place, and it is put back over it', () => {
    const { log, shades } = duskAt(40);

    expect(log.filter((entry) => entry === 'it')).toHaveLength(1);
    for (const x of [1, 60, 137, 199, 260, 270, 340, 380]) {
      for (const y of [4, 100, 136, 150, 210]) {
        expect(over(shades, ISLAND.left + x, y).length, `${x} ${y}`).toBe(1);
      }
    }
  });

  it('leaves the slabs lit where the water will not stand up', () => {
    const { game, boss, shades } = duskAt(FIRST - 2);
    const floors = dryFloors(game, boss.move.columns, boss.moveTime);
    for (const { row, stretches } of floors) {
      for (const { left, right, lit } of stretches) {
        const [{ alpha }] = over(shades, (left + right) / 2, row);

        expect(alpha > 0.5).toBe(lit < 0.5);
      }
    }

    expect(floors.map(({ row }) => row)).toEqual([136, 152]);
  });
});
