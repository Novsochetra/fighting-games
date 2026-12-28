import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { RENDER_SCALE, VIEW_WIDTH } from '../../../src/config.js';
import { BC_GATE } from '../../../src/data/bc-gate.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { drawGate, flameFrame, gateFrame } from '../../../src/render/scene/props/bc-gate.js';
import { cueGateDay } from '../../../src/sim/stage/gate-day.js';
import { pngSize } from '../../support/png-size.js';

const PROPS = fileURLToPath(new URL('../../../assets/sprites/props/', import.meta.url));
const mission = MISSIONS.find(({ theme }) => theme === 'banteayChhmar');
const index = MISSIONS.indexOf(mission);
const wall = mission.props.at(-1);
const sanctuary = mission.zones.at(-1);
const SUN_BACK = 1000;
const opensAt = SUN_BACK + BC_GATE.opensAfter;

const fighting = (tickCount, stage = {}) => ({ tickCount, stage, missionIndex: index });

describe("Banteay Chhmar's west gate", () => {
  it('stands whole on the last screen, its right edge the end of the road', () => {
    const { width, feetX, paintedRight } = PROP_SPRITES[wall.kind];

    expect(wall.kind).toBe(BC_GATE.door);
    expect(paintedRight).toBe(width);
    expect(wall.x + (paintedRight - feetX) / RENDER_SCALE).toBe(mission.length);
    expect(wall.x - feetX / RENDER_SCALE).toBeGreaterThan(mission.length - VIEW_WIDTH);
  });

  it('has a doorway as tall as the other doors, up a flight from the terrace', () => {
    const [, top, , bottom] = PROP_SPRITES[wall.kind].doorway.opening;
    const { steps } = mission.wayOut.doorway;

    expect((bottom - top) / RENDER_SCALE).toBeGreaterThanOrEqual(40);
    expect(steps.rise).toBeGreaterThan(8);
    expect(steps.foot).toBeGreaterThan(sanctuary.left + 264);
  });

  it('stands clear of the score plate', () => {
    const top = wall.y - PROP_SPRITES[wall.kind].feetY / RENDER_SCALE;

    expect(top).toBeGreaterThanOrEqual(52);
  });

  it('has a strip with a picture the size of the door for each frame', () => {
    const door = pngSize(join(PROPS, PROP_SPRITES[wall.kind].file));
    const strip = pngSize(join(PROPS, BC_GATE.file));

    expect(strip).toEqual({
      width: door.width * (BC_GATE.frames + BC_GATE.flames),
      height: door.height,
    });
  });
});

describe('the gate opening', () => {
  it('stays shut while the sun is gone, then opens a frame at a time on the morning', () => {
    const at = (tick) => gateFrame(fighting(tick, { sunBackAt: SUN_BACK }));

    expect(gateFrame(fighting(9999))).toBe(0);
    expect(at(opensAt - 1)).toBe(0);
    expect(at(opensAt)).toBe(1);
    expect(at(opensAt + BC_GATE.frameTicks)).toBe(2);
    expect(at(opensAt + 9999)).toBe(BC_GATE.frames - 1);
  });

  it('is open to a hero on his way out', () => {
    expect(gateFrame({ ...fighting(1), gateRun: { way: 'out' } })).toBe(BC_GATE.frames - 1);
  });

  it('keeps its flame going through the frames after the doorway', () => {
    const frames = new Set(Array.from({ length: 60 }, (_, tick) => flameFrame(tick)));

    expect([...frames]).toEqual([6, 7, 8]);
  });

  it('lays the doorway and the flame over its own door only', () => {
    const calls = [];
    const painter = { context: { drawImage: (...args) => calls.push(args) } };
    const sheets = { gate: { image: { height: 192 }, ready: true } };

    drawGate(painter, { game: fighting(0), sheets, props: [{ kind: 'pineRidgeDoor' }] });
    expect(calls).toHaveLength(0);

    drawGate(painter, { game: fighting(0), sheets, props: mission.props });
    expect(calls.map(([, x]) => x)).toEqual([0, 6 * 114]);
  });

  it('is heard grinding aside and then in the drums of the village, once each', () => {
    const heard = [];
    const game = fighting(0, { sunBackAt: SUN_BACK });
    game.io = { sfx: (key) => heard.push(key) };

    for (game.tickCount = SUN_BACK; game.tickCount < opensAt + 200; game.tickCount++) {
      cueGateDay(game);
    }

    expect(heard).toEqual(BC_GATE.cues.map(({ key }) => key));
  });
});
