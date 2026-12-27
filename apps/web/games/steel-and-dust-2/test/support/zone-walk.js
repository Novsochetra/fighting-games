import { FENCE } from '../../src/data/lake-hazards.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { tick } from '../../src/sim/tick.js';
import { stand } from './ride-game.js';
import { createTestGame } from './test-game.js';

// one zone of a mission, every wave of it still to come
function open(mission, index, partner) {
  const game = createTestGame();
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  const zone = mission.zones[index];
  Object.assign(game.stage, { zoneIndex: index, waveIndex: -1, spawnQueue: [] });
  game.camera.x = zone.left;

  return { game, zone };
}

const onlyHeroes = (game) => {
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.stage.spawnQueue = [];
};

// its waves beaten, nobody in hiding and its stakes down, so only its ground is tried
function clear({ game, zone }) {
  game.stage.waveIndex = zone.waves.length - 1;
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));
  game.fences.forEach((fence) => Object.assign(fence, { hits: FENCE.hits }));
  onlyHeroes(game);

  return { game, zone };
}

export const letGo = ({ input }) =>
  Object.assign(input.held, { left: false, right: false, jump: false });

// a hero who walks the zones of one mission on a player's own inputs alone, so a gap he cannot cross fails the
// walk. `hold(game, direction, low)` presses his keys for the next tick; `low` keeps him off the decks over his head
export function createZoneWalker(theme, { hold, limit: most }) {
  const mission = MISSIONS.find((one) => one.theme === theme);
  const zoneOf = (scene) => mission.zones.findIndex((zone) => zone.scene === scene);
  const openZone = (index, { partner } = {}) => open(mission, index, partner);
  const clearedZone = (index) => clear(openZone(index));

  function walk(game, to, { low = false, limit = most } = {}) {
    const hero = game.player;
    const direction = Math.sign(to - hero.x);
    for (let i = 0; i < limit && (to - hero.x) * direction > 0; i++) {
      hold(game, direction, low);
      onlyHeroes(game);
      tick(game);
    }

    letGo(game);

    return hero.x;
  }

  function walkZone(index, { from, to, ...how }) {
    const { game, zone } = clearedZone(index);
    stand(game, game.player, zone.left + from);
    Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

    return { game, zone, reached: walk(game, zone.left + to, how) - zone.left };
  }

  return { mission, zoneOf, openZone, clearedZone, walk, walkZone };
}
