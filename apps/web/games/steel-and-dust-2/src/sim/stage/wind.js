import { GROUND_Y } from '../../config.js';
import { isInLee } from '../bosses/krut/places.js';
import { isHovering } from '../fighters/hover.js';
import { galeState } from './gale.js';
import { currentZone } from './mission.js';
import { STEP_UP, floorBelow, isWall, waterAt } from './terrain.js';

const CALM = { phase: 'calm', strength: 0, share: 0, age: 0, since: 0, side: 1 };
const NO_WIND = { cover: [] };
const LATE = 12;

// where the zone's wind is in its beat, from the clock alone so a replay blows the same: calm,
// warning (the gust is coming) or gusting, how far through that part it is (`share`) and for how
// many ticks (`age`, or `since` the warning), and which way it goes (`side`); it blows on its beat
// whether a wave is fighting there or not. A boss's gale blows over it
export function windState(game) {
  const wind = currentZone(game)?.wind;

  return galeState(game) ?? (wind?.strength ? beatOf(wind, game.tickCount) : CALM);
}

function beatOf({ strength, period, gust, warn }, tick) {
  const since = (tick % period) - (period - gust - warn);
  if (since < 0) {
    return CALM;
  }

  const side = Math.sign(strength);
  if (since < warn) {
    return { phase: 'warning', strength: 0, share: since / warn, age: since, since, side };
  }

  const age = since - warn;

  return { phase: 'gusting', strength, share: age / gust, age, since, side };
}

const covered = ({ cover, above }, { x, y }) =>
  cover.some(([from, to]) => x >= from && x <= to) || (above !== undefined && y > GROUND_Y - above);

// whether a spot is out of a wind that goes that way: under a cover of the zone's, or in the lee of one of
// the stones its boss knows (boss-places.js)
export const isCalmAt = (game, spot, side) =>
  covered(currentZone(game)?.wind ?? NO_WIND, spot) || isInLee(game, spot.x, side);

// one in the air or on the wing, or still invincible (just hauled out of a fall), rides it out
const steady = (fighter) =>
  fighter.airborne || isHovering(fighter) || fighter.state === 'ko' || fighter.invincible > 0;

// a boss's gale, and a wind that says so (`sparesFooting`), moves no raider off his post, lifts nobody onto a
// wall and takes nobody off the deck of a boat, whose rails hold; it does blow a hero over a cliff's edge
function keepsFooting({ terrain }, { y, posted }, toX) {
  const overLake = waterAt(terrain, toX)?.lake && floorBelow(terrain, toX, y) - y > STEP_UP;

  return Boolean(posted) || overLake || isWall(terrain, toX, y);
}

// heard as it is seen coming, once a gust; slow motion and a freeze let ticks go by unplayed, so it may
// start a little late, but not once its swell would no longer end with the warning
function warnAloud(game, { phase, age }, wind) {
  const from = game.tickCount - age;
  if (phase === 'warning' && age < LATE && wind.sound && game.gustHeard !== from) {
    game.gustHeard = from;
    game.io.sfx(wind.sound, false);
  }
}

export function updateWind(game) {
  const state = windState(game);
  const wind = currentZone(game)?.wind ?? NO_WIND;
  warnAloud(game, state, wind);
  if (state.phase !== 'gusting') {
    return;
  }

  const spares = wind.sparesFooting || Boolean(galeState(game));
  for (const fighter of game.fighters) {
    const toX = fighter.x + state.strength;
    const isHeld = spares && keepsFooting(game, fighter, toX);
    if (!steady(fighter) && !isCalmAt(game, fighter, state.side) && !isHeld) {
      fighter.x = toX;
    }
  }
}
