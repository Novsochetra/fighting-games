import { BOAT_KINDS } from '../../data/boats.js';
import { heroNear } from '../coop/heroes.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { jump } from '../fighters/actions.js';
import { ridesBoat } from '../hazards/boat-motion.js';
import { releaseToken, takeToken } from '../fighters/tokens.js';
import { missionOf } from './mission.js';

const READY = new Set(['idle', 'walk']);
// one who waits hops on the spot and shakes what he holds, no more than so many of them
const JEER = { vy: -2.2, men: 2 };

const isFoe = ({ side, def, state }) => side === 'enemy' && !def.boss && state !== 'ko';

const isSeen = (game, { x }) => {
  const { left, right } = screenEdges(game);

  return x > left && x < right;
};

const mayPress = ({ state, airborne, aboard, posted, entering, def }) =>
  READY.has(state) && !(airborne || aboard || posted || entering || def.ranged);

const isBlow = ({ fighters }) => fighters.some(({ hitstop }) => hitstop > 0);

// the turn goes to him, if another has to give it up for that
function giveTurn(game, raider) {
  if (!raider.hasToken && game.attackTokens === 0) {
    const holder = game.fighters.find((one) => one.hasToken && READY.has(one.state));
    if (holder) {
      releaseToken(game, holder);
    }
  }

  raider.ai.cooldown = 0;

  return raider.hasToken || takeToken(game, raider);
}

// a cart goes on under him with the deck it lies beside, and would leave him in the air
function paceUnder(game, raider) {
  const { target } = game.boats.find((boat) => ridesBoat(boat, raider)) ?? {};

  return target?.moving ? BOAT_KINDS[target.kind].speed : 0;
}

function jeer(game, raider) {
  jump(game, raider, { vy: JEER.vy, vx: paceUnder(game, raider) });
}

function pressOn(game, men) {
  const away = (one) => Math.abs(one.x - heroNear(game, one.x).x);
  const [nearest, ...others] = men.filter(mayPress).sort((one, other) => away(one) - away(other));
  if (!nearest) {
    return;
  }

  giveTurn(game, nearest);
  others.slice(0, JEER.men).forEach((one) => jeer(game, one));
}

// on a road whose raiders end a lull (`lullEnds` on its mission, the ticks one lasts) they never just stand there with
// the hero in sight: once nobody has struck a blow for so long the nearest comes at him, and the others jeer
export function endLull(game) {
  const { lullEnds } = missionOf(game);
  if (!lullEnds) {
    return;
  }

  const { stage } = game;
  const men = game.fighters.filter((one) => isFoe(one) && isSeen(game, one));
  stage.lull = game.boss || men.length === 0 || isBlow(game) ? 0 : (stage.lull ?? 0) + 1;
  if (stage.lull >= lullEnds) {
    stage.lull = 0;
    pressOn(game, men);
  }
}
