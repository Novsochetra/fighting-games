import { cameraTarget } from '../../src/sim/stage/camera.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { tick } from '../../src/sim/tick.js';
import { BENG_MEALEA, zoneOf } from './beng-mealea-route.js';
import { stand } from './ride-game.js';
import { seededRandom } from './seeded-random.js';
import { createTestGame } from './test-game.js';

const originalRandom = Math.random;

export const restoreRandom = () => {
  Math.random = originalRandom;
};

// the raiders of the waves before are beaten, so none of them is behind his cover or at his post
function beatenUpTo(game, { zoneIndex, waveIndex }) {
  const isBeaten = ({ zone, wave }) => zone < zoneIndex || (zone === zoneIndex && wave < waveIndex);

  for (const cover of game.covers.filter(({ claim }) => claim && isBeaten(claim))) {
    cover.hider = null;
  }
}

function standAt(game, x) {
  stand(game, game.player, x);
  game.camera.x = cameraTarget(game);
}

function holdStill(game) {
  const { player } = game;
  Object.assign(player, { hp: player.maxHp, invincible: 99 });
}

// a hero nothing can touch at `x` in the zone, as the wave comes: he calls it from where it starts and
// is back at `x` before its first raider is in
export function waveCalled(scene, wave, { x, seed = 1 }) {
  Math.random = seededRandom(seed);
  const zoneIndex = zoneOf(scene);
  const zone = BENG_MEALEA.zones[zoneIndex];
  const game = createTestGame();
  selectMission(game, BENG_MEALEA.index);
  startPlay(game);
  game.fighters = [game.player];
  Object.assign(game, { gateRun: null, arena: { left: zone.left, right: zone.right } });
  Object.assign(game.stage, { zoneIndex, waveIndex: wave - 1, posted: zoneIndex });
  beatenUpTo(game, { zoneIndex, waveIndex: wave });

  standAt(game, zone.waves[wave].at);
  while (game.stage.waveIndex < wave) {
    holdStill(game);
    tick(game);
  }

  standAt(game, zone.left + x);

  return { game, zone };
}

// every raider who comes in the next `ticks`: where he was made, and where he is or fell. The hero
// stands where he is and strikes nobody
export function watch(game, ticks) {
  const seen = new Map();
  const { x } = game.player;
  for (let i = 0; i < ticks; i++) {
    holdStill(game);
    game.player.x = x;
    tick(game);
    for (const raider of game.fighters.filter(({ side }) => side === 'enemy')) {
      const one = seen.get(raider) ?? { raider, kind: raider.kind, madeAt: raider.x, came: i };
      seen.set(raider, one);
      if (raider.state === 'ko') {
        one.fell ??= i - one.came;
      }
    }
  }

  return [...seen.values()];
}
