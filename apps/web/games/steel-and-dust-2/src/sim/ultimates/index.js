import { heroById } from '../../data/heroes.js';
import { ultimateOf } from '../../data/ultimates/index.js';
import { spendUlt } from '../combat/ult-bar.js';
import { themeOf } from '../fighters/hero-colors.js';
import { shake } from '../fx/camera-fx.js';
import { buzz } from '../fx/haptics.js';
import { addSparks } from '../fx/particles.js';
import { placeOnGround } from '../fighters/terrain-motion.js';
import { waterAt } from '../stage/terrain.js';
import { runAbsoluteZero } from './absolute-zero.js';
import { runBlueCyclone } from './blue-cyclone.js';
import { runCrimsonStorm } from './crimson-storm.js';
import { runNightOfBlades } from './night-of-blades.js';
import { runThousandCuts } from './thousand-cuts.js';
import { runPhoenixPyre } from './phoenix-pyre.js';
import { runPoundingLion } from './pounding-lion.js';
import { runShadowCrew } from './shadow-crew.js';
import { runSilentBlossom } from './silent-blossom.js';
import { runStampede } from './stampede.js';
import { runSwarmNova } from './swarm-nova.js';
import { runThornwood } from './thornwood.js';
import { runWrathOfThunder } from './wrath-of-thunder.js';
import { heroIdOf } from '../coop/heroes.js';

const RUN_BY_HERO = {
  moss: runThornwood,
  firefly: runSwarmNova,
  antler: runStampede,
  blue: runAbsoluteZero,
  ember: runPhoenixPyre,
  bokator: runPoundingLion,
  angkor: runThousandCuts,
  breakspin: runShadowCrew,
  redstorm: runCrimsonStorm,
  thundermaster: runWrathOfThunder,
  bluetiger: runBlueCyclone,
  nightviper: runNightOfBlades,
  blossomronin: runSilentBlossom,
};

export function startUlt(game, player) {
  Object.assign(player, { state: 'ult', stateTime: 0, move: null, hitboxActive: false });
  player.trail.length = 0;
  Object.assign(player, { vx: 0, vy: 0, invincible: 999, ultFrame: ['ult', 0] });
  spendUlt(game);
  game.ultFreeze = ultimateOf(heroIdOf(game, player)).intro;
  game.io.sfx('ult');
  buzz(game, 'ultimate');
  shake(game, 2, 12);
  const color = themeOf(game, player).ult.edge;
  addSparks(game, { x: player.x, y: player.y - 24, count: 16, color, speed: 3.4 });
}

// a rush over a lake may end beside the deck it began on, and he would drop off it
function setDown({ terrain }, player) {
  if (waterAt(terrain, player.x)?.footing !== undefined) {
    placeOnGround(terrain, player);
  }
}

// each hero runs its own ultimate; the world stands still while its cut-in plays
export function updateUlt(game, player) {
  const time = ++player.stateTime;
  RUN_BY_HERO[heroById(heroIdOf(game, player)).id](game, player, time);
  if (player.state !== 'ult') {
    setDown(game, player);
  }
}
