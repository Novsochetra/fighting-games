import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { TA_PROHM as BACKDROP } from '../../../src/data/backdrops/ta-prohm.js';
import { TEMPLE_YARD } from '../../../src/data/missions/specs/15-ta-prohm-yard.js';
import { GREAT_TREE } from '../../../src/data/missions/specs/15-ta-prohm-tree.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { pngSize } from '../../support/png-size.js';
import { routeGame, startAt } from '../../support/route-walker.js';
import { runTicks } from '../../support/test-game.js';

const GOPURA = { from: 276, to: 468, top: 80 };

const sizeOf = (file) =>
  pngSize(
    fileURLToPath(new URL(`../../../assets/backdrops/ta-prohm/${file}.png`, import.meta.url)),
  );

const riseOf = ({ y }) => GROUND_Y - y;

describe('Ta Prohm, as the third round of notes from the map tour found it', () => {
  it('has no lit picture for the lift, whose lotus showed as a flat yellow disc', () => {
    expect(BACKDROP.rides.rootLift.carrier.lit).toBeUndefined();
  });

  it('hangs no blocks over the fallen gopura', () => {
    const over = TEMPLE_YARD.blocks.filter(([from, to]) => from < GOPURA.to && to > GOPURA.from);

    expect(over).toEqual([]);
  });

  it('brings a raider on the road up onto the fallen gopura, to a hero who stands there', () => {
    const { game, at } = routeGame('taProhm', 0);
    startAt(game, at(400), { onDeck: true });
    game.arena = { left: at(0), right: at(700) };
    game.camera.x = at(240);

    spawnEnemy(game, 'knife', 1);
    const raider = game.fighters.at(-1);
    Object.assign(raider, { x: at(456), y: GROUND_Y - 16, entering: false });

    let highest = riseOf(raider);
    for (let i = 0; i < 200; i++) {
      runTicks(game, 1);
      highest = raider.airborne ? highest : Math.max(highest, riseOf(raider));
    }

    expect(highest).toBe(GOPURA.top);
  });

  it("stands a whole tower at the court's left end, its top in view, over the end of the wall", () => {
    const [at, , , lift] = GREAT_TREE.dress.find(([, name]) => name === 'court-tower');
    const { width, height } = sizeOf('dress/court-tower');
    const [, rise] = GREAT_TREE.ground.findLast(([x]) => x <= at);
    const wallStarts = 47;

    expect(GROUND_Y - rise - lift - height).toBeGreaterThanOrEqual(0);
    expect(at + width / 2).toBeGreaterThan(wallStarts);
    expect(at - width / 2).toBeLessThan(0);
  });
});
