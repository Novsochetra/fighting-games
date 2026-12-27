import { FX_COLORS } from '../../../art/fx-colors.js';
import { smoothstep } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { takeRow } from '../../fighters/hover.js';
import { goldMotes } from '../../fx/flood-fx.js';
import { fxBetween } from '../../fx/fx-random.js';
import { trickleGrit } from '../../fx/grit-fx.js';
import { addDust } from '../../fx/particles.js';
import { shedFeathers } from '../../hazards/krut-feathers.js';
import { dropKeepsake } from '../../hazards/krut-keepsake.js';
import { releaseLoot } from '../../items/held-loot.js';
import { calmGale } from '../../stage/gale.js';
import { flashStone } from '../stone-light.js';
import {
  BOW_LASTS,
  FOLD_LASTS,
  ON_LEDGE,
  RAISE_LASTS,
  SPRINGS_AT,
  STEP_LASTS,
  STONE_LASTS,
} from './calm-frames.js';
import { setDown } from './flight.js';
import { middleOf, nicheOf } from './places.js';

const GLIDE_LASTS = 84;
// from the ground he lifts once more on his way to the middle
const LIFTS = 44;
const LOOK_LASTS = 44;
// a frame of his walk covers this much ground (krut.png), so his feet do not slide
const PACE = 6 / 7;
const TALL = 82;
const HALF = 22;
// the last feather leaves the tip of his raised wing when the stone has come half way up him
const LEAVES_AT = 30;
const IN_THE_AIR = ON_LEDGE - SPRINGS_AT;

function goTo(boss, phase) {
  Object.assign(boss.yielding, { phase, time: 0 });
}

const faceHero = (game, boss) => {
  boss.facing = heroNear(game, boss.x).x >= boss.x ? 1 : -1;
};

// the wind is his, and falls with his anger; the numbers of the last blows go with it, off his face
function start(game, boss) {
  game.floaters = [];
  calmGale(game);
  shedFeathers(game);
  boss.yielding.from = { x: boss.x, y: boss.y };
  goTo(boss, 'glide');
}

function glide(game, boss, { time, from }) {
  const to = middleOf(game);
  const share = smoothstep(time / GLIDE_LASTS);
  const lift = LIFTS * 4 * share * (1 - share) * (to.y - from.y < LIFTS ? 1 : 0);
  boss.x = from.x + (to.x - from.x) * share;
  takeRow(boss, from.y + (to.y - from.y) * share - lift);
  if (time >= GLIDE_LASTS) {
    setDown(game, boss);
    faceHero(game, boss);
    addDust(game, { x: boss.x, y: boss.y, count: 8 });
    game.io.sfx('land', false, { x: boss.x });
    goTo(boss, 'fold');
  }
}

const then =
  (lasts, next) =>
  (game, boss, { time }) => {
    if (time >= lasts) {
      next(game, boss);
    }
  };

function setOutHome(game, boss) {
  const niche = nicheOf(game);
  if (!niche) {
    goTo(boss, 'raise');
    return;
  }

  boss.facing = Math.sign(niche.x - boss.x) || boss.facing;
  goTo(boss, 'walk');
}

function walk(game, boss) {
  const gap = nicheOf(game).x - boss.x;
  boss.x += Math.sign(gap) * Math.min(Math.abs(gap), PACE);
  if (Math.abs(gap) <= PACE) {
    boss.yielding.from = { x: boss.x, y: boss.y };
    goTo(boss, 'step');
  }
}

function step(game, boss, { time, from }) {
  const { y } = nicheOf(game);
  takeRow(boss, from.y + (y - from.y) * smoothstep((time - SPRINGS_AT) / IN_THE_AIR));
  if (time === SPRINGS_AT) {
    game.io.sfx('wingBeat', false, { x: boss.x });
  }

  if (time >= STEP_LASTS) {
    goTo(boss, 'raise');
  }
}

function turnToStone(game, boss, { time }) {
  const { x, y } = boss;
  const line = y - TALL * Math.min(1, time / STONE_LASTS);
  goldMotes(game, { x, y: line });
  trickleGrit(game, { x: x + fxBetween(game, -HALF, HALF), y: line, colors: FX_COLORS.courtStone });
  if (time === 1) {
    game.io.sfx('reform', false, { x });
  }

  if (time === LEAVES_AT) {
    dropKeepsake(game, boss);
  }

  if (time >= STONE_LASTS) {
    flashStone(game, { x, y: y - TALL / 2 });
    releaseLoot(game, boss);
    goTo(boss, 'rest');
  }
}

const to = (phase) => (_game, boss) => goTo(boss, phase);

const PHASES = {
  start,
  glide,
  fold: then(FOLD_LASTS, to('look')),
  look: then(LOOK_LASTS, to('bow')),
  bow: then(BOW_LASTS, setOutHome),
  walk,
  step,
  raise: then(RAISE_LASTS, to('stone')),
  stone: turnToStone,
  rest: () => {},
};

// a road with no niche of his has him turn to stone where he stands
export function endOfKrut(game, boss) {
  const { yielding } = boss;
  yielding.time++;
  PHASES[yielding.phase](game, boss, yielding);
}
