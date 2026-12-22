import { afterEach, describe, expect, it } from 'vitest';

import { lookAt, showMission } from '../../../../../dev/tour/src/editor/live-mission.js';
import { applyOps } from '../../../../../dev/tour/src/editor/spec-ops.js';
import { MISSION_SPECS, MISSIONS } from '../../../../../src/data/missions/index.js';
import { startPlay } from '../../../../../src/sim/stage/flow.js';
import { createScenarioGame } from '../../../../support/game-driver.js';
import { TOWER, toppleGame, toppleSpec } from '../../../../support/topple-game.js';

const KOH_KER = 16;
const MOAT = 1;
const original = MISSIONS[KOH_KER];

function live() {
  const game = createScenarioGame('moss', KOH_KER);
  startPlay(game);
  const view = { drawnTick: 5 };

  return { game, view, handle: { missions: MISSIONS, view: () => view } };
}

const set = (list, index, path, value) => ({ op: 'set', zone: MOAT, list, index, path, value });

afterEach(() => {
  MISSIONS[KOH_KER] = original;
});

describe('an edited mission shown in the game while it runs', () => {
  it('moves its jars, decks and fences in the run at once, and draws the frame again', () => {
    const { game, view, handle } = live();
    const spec = MISSION_SPECS[KOH_KER];
    const moat = spec.zones[MOAT];
    const edited = applyOps(spec, [
      set('breakables', 0, [0], moat.breakables[0][0] + 30),
      set('platforms', 0, ['at'], moat.platforms[0].at + 12),
      set('fences', 0, [], moat.fences[0] - 40),
    ]);
    const left = MISSIONS[KOH_KER].zones[MOAT].left;
    const jarBefore = game.breakables.find((jar) => jar.x === left + moat.breakables[0][0]);

    showMission({ handle, game }, KOH_KER, edited);

    expect(jarBefore).toBeDefined();
    expect(game.breakables.some((jar) => jar.x === left + moat.breakables[0][0] + 30)).toBe(true);
    expect(game.terrain.platforms.some((deck) => deck.x === left + moat.platforms[0].at + 12)).toBe(
      true,
    );
    expect(game.fences.some((fence) => fence.x === left + moat.fences[0] - 40)).toBe(true);
    expect(MISSIONS[KOH_KER]).not.toBe(original);
    expect(view.drawnTick).toBeNull();
  });

  it('looks along the road with the hero brought there, the camera where it was asked', () => {
    const { game, handle } = live();
    lookAt({ handle, game }, 1408);

    expect(game.camera.x).toBe(1408);
    expect(game.player.x).toBeGreaterThan(1408);
    expect(game.player.x).toBeLessThan(1408 + 384);
  });
});

describe('a bridge to fell on an edited mission', () => {
  it('moves with its shores in the run, down if the hero is past it, up if he is not', () => {
    const { game, at, restore } = toppleGame();
    const handle = { missions: [...MISSIONS], view: () => null };
    const moved = { ...TOWER, shores: [{ at: 470 }] };
    game.player.x = at(200);
    showMission({ handle, game }, 0, toppleSpec({ topples: [moved] }));

    expect(game.topples[0]).toMatchObject({ state: 'standing', shores: [{ x: at(470) }] });
    expect(game.terrain.platforms).toEqual([]);

    game.player.x = at(720);
    showMission({ handle, game }, 0, toppleSpec({ topples: [moved] }));

    expect(game.topples[0].state).toBe('down');
    expect(game.terrain.platforms).toHaveLength(1);
    restore();
  });
});
