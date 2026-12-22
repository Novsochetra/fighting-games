import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { screenEdges } from '../../../src/sim/fighters/arena-bounds.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { updateRaiderBoat } from '../../../src/sim/hazards/raider-boats.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { SAMBOR, zoneOf } from '../../support/sambor-route.js';
import { createTestGame } from '../../support/test-game.js';

const RAFT = zoneOf('raft');
const due = (kind, side) => ({ kind, side, ambush: 'boat', delay: 28 });

// the ferry under way, `past` px from the near landing, with the rest of a wave still to come
function ferry(spawnQueue, past = 420) {
  const game = createTestGame();
  selectMission(game, SAMBOR.index);
  startPlay(game);
  Object.assign(game.stage, { zoneIndex: RAFT, spawnQueue });
  const { left } = SAMBOR.zones[RAFT];
  game.boats.forEach((boat, i) => {
    boat.x = left + past + i * 130;
  });
  Object.assign(game.player, { x: game.boats[0].x + 40, y: game.boats[0].y });
  game.camera.x = game.player.x - 190;

  return game;
}

const canoesOf = (game) => game.boats.filter((boat) => boat.raiders);
const kindsIn = (canoe) => canoe.raiders.map((raider) => raider.kind);

describe('a canoe and its crew', () => {
  it('brings in all of a wave that is due from its side, seated apart and out of sight', () => {
    const game = ferry([due('shield', 1), due('grunt', -1)]);
    launchRaiderBoat(game, { kind: 'hauler', side: -1 });
    const [canoe] = canoesOf(game);
    const [first, second] = canoe.raiders;

    expect(kindsIn(canoe)).toEqual(['hauler', 'grunt']);
    expect(game.stage.spawnQueue).toEqual([due('shield', 1)]);
    expect(first.x - second.x).toBe(BOAT_KINDS.spCanoe.width / 2);
    expect(first.x).toBeLessThan(screenEdges(game).left);
  });

  it('takes along whoever would come over the far landing', () => {
    const game = ferry([due('assassin', 1)], 650);
    launchRaiderBoat(game, { kind: 'knife', side: -1 });

    expect(kindsIn(canoesOf(game)[0])).toEqual(['knife', 'assassin']);
    expect(game.stage.spawnQueue).toEqual([]);
  });

  it('never comes in on the tail of another: the next lies off the screen until it is gone', () => {
    const game = ferry([]);
    launchRaiderBoat(game, { kind: 'knife', side: -1 });
    launchRaiderBoat(game, { kind: 'grunt', side: -1 });
    const [first, second] = canoesOf(game);
    const run = () => [first, second].forEach((canoe) => updateRaiderBoat(game, canoe));
    for (let tick = 0; tick < 120; tick++) {
      run();
    }

    const { left } = screenEdges(game);

    expect(first.x + first.width).toBeGreaterThan(left + 60);
    expect(second.x + second.width).toBeLessThan(left);

    game.boats.splice(game.boats.indexOf(first), 1);
    for (let tick = 0; tick < 120; tick++) {
      updateRaiderBoat(game, second);
    }

    expect(second.x + second.width).toBeGreaterThan(left + 60);
  });
});
