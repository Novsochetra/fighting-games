import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawCourtDusk } from '../../../../src/render/scene/court-dusk.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const THEME = 'courtDuskTest';
const MISSION = { theme: THEME, zones: [{ left: 7080, scene: 'court' }] };

const lampsAt = (...lit) => lit.map((share, turn) => ({ left: 7080, turn, lit: share }));

function drawn({ lamps, courtDusk = ['night', 0.4] }) {
  const { context, log } = createRecordingContext(null);
  const game = { lamps, stage: { zoneIndex: 0 } };
  const backdrop = { zoneScenes: { byName: { court: { grade: { courtDusk } } } } };
  drawCourtDusk(createPainter(context), { game, backdrop, mission: MISSION, cameraX: 7080 });

  return log;
}

describe('the dusk of a court whose lamps go out', () => {
  beforeEach(() => {
    PAINTED_THEMES[THEME] = { grade: { night: 'teal' } };
  });

  afterEach(() => {
    delete PAINTED_THEMES[THEME];
  });

  it('is not there while all of them burn', () => {
    expect(drawn({ lamps: lampsAt(1, 1) })).toEqual([]);
  });

  it('comes as they die, over what the camera sees of the court', () => {
    const half = drawn({ lamps: lampsAt(0, 1) });

    expect(half).toContain('globalAlpha=0.2');
    expect(half).toContain('fillStyle=teal');
    expect(half).toContain('fillRect(7080,0,384,216)');
    expect(drawn({ lamps: lampsAt(0, 0) })).toContain('globalAlpha=0.4');
  });

  it('leaves alone a scene that asks for none, and a zone with no lamps', () => {
    expect(drawn({ lamps: lampsAt(0, 0), courtDusk: null })).toEqual([]);
    expect(drawn({ lamps: [] })).toEqual([]);
  });

  it('is lifted by the lamp over the way out, and not brought by it', () => {
    const gate = (lit) => ({ left: 7080, place: 'gate', lit });

    expect(drawn({ lamps: [...lampsAt(1, 1), gate(0)] })).toEqual([]);
    expect(drawn({ lamps: [...lampsAt(0, 0), gate(0.5)] })).toContain('globalAlpha=0.2');
    expect(drawn({ lamps: [...lampsAt(0, 0), gate(1)] })).toEqual([]);
  });
});
