import { VIEW_WIDTH } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { defaultSettings } from '../../../../src/data/settings.js';
import { heroesOf } from '../../../../src/sim/coop/heroes.js';
import { startCoop } from '../../../../src/sim/coop/partner.js';
import { createGame } from '../../../../src/sim/create-game.js';
import { placeOnTitle, selectMission, startPlay } from '../../../../src/sim/stage/flow.js';
import { groundAt } from '../../../../src/sim/stage/terrain.js';
import { tick } from '../../../../src/sim/tick.js';

const LONGEST_WAIT = 3000;
const HERO_WAITS = 200;

export function stand(game, hero, x) {
  const still = { vx: 0, vy: 0, airborne: false, state: 'idle', move: null };
  Object.assign(hero, { x, y: groundAt(game.terrain, x), ...still, hitstun: 0, invincible: 0 });
}

export function newGame(hero) {
  const game = createGame({
    settings: { ...defaultSettings(false), hero },
    device: { coarsePointer: false, touchUsed: false },
    records: { bestCombo: 0, bestScore: 0 },
    hintsSeen: {},
  });
  placeOnTitle(game);

  return game;
}

function runUntil(game, isSo) {
  for (let i = 0; i < LONGEST_WAIT; i++) {
    tick(game);
    if (isSo()) {
      return;
    }
  }

  throw new Error('The boss never came.');
}

function toHisCourt(game, zone) {
  const left = zone.right - VIEW_WIDTH;
  const zoneIndex = game.stage.zoneIndex;
  Object.assign(game.stage, { zoneIndex, waveIndex: zone.waves.length - 2, spawnQueue: [] });
  Object.assign(game, { arena: { left, right: zone.right }, hint: null, banner: null });
  game.camera.x = left;
  heroesOf(game).forEach((hero, i) => stand(game, hero, left + HERO_WAITS - i * 24));

  return left;
}

// a fight of its own for each scene, so nothing of the one before is left in it: the boss of `theme` as he comes
// (`entrance`) or once he stands there. `left` is the left end of his screen on the road
export function meetBoss({ theme, kind, rises }, { hero = 'moss', partner, entrance = false }) {
  const mission = MISSIONS.find((one) => one.theme === theme);
  const game = newGame(hero);
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, mission.index);
  startPlay(game);
  // the renderer alone counts the wipe down a mission begins in, and nothing is drawn of these ticks
  game.fadeIn = 0;
  game.stage.zoneIndex = mission.zones.length - 1;
  const left = toHisCourt(game, mission.zones[game.stage.zoneIndex]);
  const isReady = entrance
    ? () => game.boss
    : () => game.boss?.duel && game.boss.move?.id !== rises;
  runUntil(game, () => {
    game.fighters = game.fighters.filter((one) => one.side === 'player' || one.kind === kind);

    return isReady();
  });

  return { game, left };
}
