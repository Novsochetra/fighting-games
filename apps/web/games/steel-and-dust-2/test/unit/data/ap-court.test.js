import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { BENG_MEALEA } from '../../../src/data/missions/specs/24-beng-mealea.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { loadZoneScenes } from '../../../src/render/scene/zone-scenes-load.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { TrackedImage } from '../../support/tracked-image.js';

const PROPS = join(import.meta.dirname, '../../../assets/sprites/props');
const ROAD = 184;
const LAMP = { half: 9, tall: 26 };
const FLAME = { half: 4, tall: 10 };

const mission = MISSIONS.find(({ theme }) => theme === 'bengMealea');
const court = BENG_MEALEA.zones.at(-1);
const { left } = mission.zones.at(-1);

// whether the last gate, drawn over all that stands on the court, covers any of a box on it
function isBehindGate({ from, to, top, bottom }) {
  const gate = mission.props.at(-1);
  const { file, feetY } = PROP_SPRITES[gate.kind];
  const picture = readPngAlpha(join(PROPS, file));
  const at = { x: mission.wayOut.face, y: gate.y - feetY / 2 };
  for (let x = Math.round((left + from - at.x) * 2); x < (left + to - at.x) * 2; x++) {
    for (let y = Math.round((ROAD - top - at.y) * 2); y < (ROAD - bottom - at.y) * 2; y++) {
      const isInside = x >= 0 && y >= 0 && x < picture.width && y < picture.height;
      if (isInside && picture.alpha(x, y)) {
        return true;
      }
    }
  }

  return false;
}

const flameBox = ([at, rise]) => ({
  from: at - FLAME.half,
  to: at + FLAME.half,
  top: rise + FLAME.tall,
  bottom: rise - 2,
});

// what is played over the gate, which is a door and drawn over all the road is dressed with
const overGate = PAINTED_BACKDROPS.bengMealea.scenes.sanctuary.ambient
  .filter(({ kind, plane }) => kind === 'loops' && plane === 'behind')
  .flatMap(({ loops }) => loops);

describe("the lamps of the Ap's court", () => {
  const stands = court.dress.filter(([, piece]) => piece === 'heap-lamp-court-dark');
  const gateStand = overGate.find(({ frames }) => frames.includes('dress/heap-lamp-gate'));

  it('are five and the gate’s own, each flame on a stand of its own', () => {
    expect(court.lamps).toHaveLength(5);
    expect(stands).toHaveLength(5);
    court.lamps.forEach(([at, rise], i) => {
      const [stand, , raise = 0] = stands[i];
      const floor = ROAD - groundAt(mission.terrain, left + stand) + raise;
      expect(at, `lamp ${i}`).toBe(stand - 1);
      expect(rise, `lamp ${i}`).toBe(floor + 23);
    });

    // its foot is set a row into the porch of the gate
    const [at, rise] = court.gateLamp;
    expect(gateStand.x).toBe(at + 1);
    expect(rise).toBe(ROAD + 1 - gateStand.foot + 23);
  });

  it('burn where the last gate and the hoist leave them to be seen', () => {
    const HOIST_ENDS = 104;
    for (const [at, , raise = 0] of stands) {
      const foot = ROAD - groundAt(mission.terrain, left + at) + raise;
      // its foot is set a row into what it stands on
      const rows = { top: foot + LAMP.tall, bottom: foot + 1 };
      const box = { from: at - LAMP.half, to: at + LAMP.half, ...rows };
      expect(isBehindGate(box), `stand at ${at}`).toBe(false);
      expect(at - FLAME.half, `stand at ${at}`).toBeGreaterThan(HOIST_ENDS);
    }

    for (const flame of court.lamps) {
      expect(isBehindGate(flameBox(flame)), `flame at ${flame[0]}`).toBe(false);
    }
  });

  it('leave the gate’s apart: her light goes home to one lamp, by the door', () => {
    const [at, rise] = court.gateLamp;
    const { left: door } = mission.wayOut.doorway;
    const nearest = Math.min(
      ...court.lamps.map(([other, height]) => Math.hypot(other - at, height - rise)),
    );
    expect(nearest).toBeGreaterThan(40);
    expect(door - left - at).toBeGreaterThan(20);
    expect(door - left - at).toBeLessThan(70);
  });
});

describe("the fireflies of the Ap's court", () => {
  const loaders = {
    createImage: () => new TrackedImage(),
    createCanvas: (width, height) => new RecordingCanvas(width, height),
    baseUrl: '',
  };
  const scenes = loadZoneScenes(loaders, PAINTED_BACKDROPS.bengMealea);
  const { ambient, whileLit, afterBoss } = scenes.byName.sanctuary;
  // a few keep to the shaft the hoist came up, left of the court, where nobody fights
  const SHAFT_ENDS = 96;
  const isOverCourt = ({ name, x, sway }) =>
    name === 'heap-spark' && x + (sway?.reach ?? 0) >= SHAFT_ENDS;
  const swarms = (air) =>
    (air ?? []).filter(({ kind, lights = [] }) => kind === 'fireflies' || lights.some(isOverCourt))
      .length;

  it('are there before she comes and after she has gone home, never over the fight', () => {
    expect(swarms(ambient)).toBe(0);
    expect(swarms(whileLit)).toBe(1);
    expect(swarms(afterBoss)).toBe(1);
  });
});
