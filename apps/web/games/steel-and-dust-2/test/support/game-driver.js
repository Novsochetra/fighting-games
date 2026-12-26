import { shoreToStrike } from '../../dev/tour/src/autopilot/shores.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { defaultSettings } from '../../src/data/settings.js';
import { canAffordHeavy } from '../../src/sim/combat/ult-bar.js';
import { createGame } from '../../src/sim/create-game.js';
import { isFlat } from '../../src/sim/fighters/terrain-motion.js';
import { continueRun, resumePlay, selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../src/sim/stage/spawn-enemy.js';
import { groundAt, isWall, waterAt } from '../../src/sim/stage/terrain.js';
import { tick } from '../../src/sim/tick.js';
import { snapshotGame } from './snapshot.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { steerPartner } from './partner-bot.js';

const ACTION_FOR_KEY = {
  L: 'light',
  K: 'heavy',
  w1: 'weapon1',
  w2: 'weapon2',
  w3: 'weapon3',
  w4: 'weapon4',
  fill: 'fillUlt',
};
const MENU_ACTIONS = { play: startPlay, resume: resumePlay, continue: continueRun };
const LOOK_AHEAD = 6;
const WALKED_IN = 130;

// the hero is on his feet at the face of a rise too tall to walk up, or at the edge of a moat;
// never on a flat road
function wallAhead(game) {
  const { player, terrain } = game;
  if (isFlat(terrain) || player.airborne) {
    return false;
  }

  const aheadX = player.x + player.facing * LOOK_AHEAD;

  return isWall(terrain, aheadX, player.y) || waterAt(terrain, aheadX) !== null;
}

// a run may start at a later zone of its road, the hero stood where he walks in from the zone before
function enterZone(game, index) {
  const zone = MISSIONS[game.missionIndex].zones[index];
  const x = zone.left + WALKED_IN;

  Object.assign(game.stage, { zoneIndex: index, roadFrom: zone.left });
  game.camera.x = zone.left;
  game.crates = [];
  for (const hero of game.fighters.filter((fighter) => fighter.side === 'player')) {
    Object.assign(hero, { x, y: groundAt(game.terrain, x) });
  }
}

// a `partner` Shade makes it a run for two
export function createScenarioGame(hero, mission = 0, partner = null) {
  const game = createGame({
    settings: { ...defaultSettings(false), training: true, aim: true, ...(hero && { hero }) },
    device: { coarsePointer: false, touchUsed: false },
    records: { bestCombo: 0, bestScore: 0 },
    hintsSeen: {},
    io: {},
  });
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, mission);

  return game;
}

export function createGameDriver(game, renderFrame) {
  const { held, pressed } = game.input;
  const tapped = [];
  const action = (key) => ACTION_FOR_KEY[key] ?? key;

  return {
    press(key) {
      pressed[action(key)] = true;
      held[action(key)] = true;
    },

    release(key) {
      held[action(key)] = false;
    },

    tap(key) {
      this.press(key);
      tapped.push(key);
    },

    act: (name) => MENU_ACTIONS[name](game),
    enterZone: (index) => enterZone(game, index),
    spawn: (kind, side) => spawnEnemy(game, kind, side),
    steerPartner: (at) => steerPartner(game.coop.input, at),
    tick: () => tick(game),

    afterTick() {
      for (const key of tapped.splice(0)) {
        held[action(key)] = false;
      }
    },

    observe: () => ({
      mode: game.mode,
      meter: game.ultMeter,
      canHeavy: canAffordHeavy(game),
      player: { x: game.player.x, y: game.player.y, state: game.player.state },
      enemies: game.fighters
        .filter((fighter) => fighter.side === 'enemy')
        .map((fighter) => ({ x: fighter.x, state: fighter.state })),
      wallAhead: wallAhead(game),
      shore: shoreToStrike(game),
    }),

    snapshot: () => snapshotGame(game),
    render: () => (renderFrame ? renderFrame(game) : null),
  };
}
