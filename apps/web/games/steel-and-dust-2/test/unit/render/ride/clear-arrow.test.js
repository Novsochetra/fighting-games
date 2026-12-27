import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { HUD_BOTTOM } from '../../../../src/render/hud/top-bar.js';
import { asideOf, clearArrow } from '../../../../src/render/ride/clear-arrow.js';
import { ARROW, LIFT } from '../../../../src/render/ride/exit-arrow.js';

const outlined = MISSIONS.findIndex((mission) => mission.outlinedWords);
const NO_COMBO = { count: 0, damage: 0 };
const roof = { x: 4656, width: 80, floor: 105 };

function waiting(fields = {}) {
  return {
    ...{ missionIndex: outlined, tickCount: 0, goArrowTime: 0, floaters: [], fighters: [] },
    ...{ camera: { x: 4356 }, combo: NO_COMBO, comboResult: null, device: {} },
    stage: { zoneIndex: 2, exit: { phase: 'wait' } },
    ...fields,
  };
}

const topOf = ({ lift }) => roof.floor - lift - ARROW.height - ARROW.bob;

describe('the arrow over a floor that gives', () => {
  it('hangs under the panels of the HUD where its floor lies high', () => {
    const place = clearArrow(waiting(), roof);

    expect(topOf(place)).toBeGreaterThan(HUD_BOTTOM);
    expect(place.lift).toBeGreaterThan(20);
    expect(place.aside).toBe(0);
  });

  it('keeps its own height over a floor that lies low', () => {
    expect(clearArrow(waiting(), { ...roof, floor: 170 }).lift).toBe(LIFT);
  });

  it('slides aside for a combo, a pixel a tick, and back once that is gone', () => {
    const game = waiting();
    clearArrow(game, roof);
    game.combo = { count: 20, damage: 173 };
    game.tickCount = 1;
    expect(clearArrow(game, roof).aside).toBe(1);
    game.tickCount = 60;
    const { aside } = clearArrow(game, roof);
    expect(aside).toBeGreaterThan(5);

    game.combo = NO_COMBO;
    game.tickCount = 200;
    expect(clearArrow(game, roof).aside).toBe(0);
  });

  it('never leaves its floor, whatever is written there', () => {
    const wall = [{ left: 0, top: 0, width: 384, height: 216 }];
    const aside = asideOf({ x: 300, width: 80, top: 49 }, wall);

    expect(340 - aside - ARROW.width / 2).toBeGreaterThanOrEqual(300);
  });

  it('is where it always was on the roads played before', () => {
    expect(clearArrow(waiting({ missionIndex: 0 }), roof)).toEqual({});
  });
});
