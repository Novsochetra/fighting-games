import { COLORS } from '../../art/colors.js';
import { LAKE_COLORS } from '../../art/lake-colors.js';
import { BOAT_KINDS } from '../../data/boats.js';
import { BOAT_WRECK } from '../../data/lake-hazards.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';
import { addSparks } from '../fx/particles.js';
import { addSplash } from '../summons/splashes.js';
import { standsAboard } from './boat-motion.js';
import { takeDecks } from './boat-roofs.js';
import { throwOverboard } from './overboard.js';

export function hullBox(boat) {
  return {
    x: boat.x,
    y: boat.y - BOAT_WRECK.hullTop,
    width: boat.width,
    height: BOAT_WRECK.hullTop + 8,
  };
}

export const isSinking = (boat) => boat.state === 'sinking' || boat.state === 'foundering';

// nobody stands on a boat going down: its deck is taken away at once, and whoever was aboard
// goes into the lake with it
export function sinkRaiderBoat(game, boat) {
  if (isSinking(boat) || !boat.raiders || BOAT_KINDS[boat.kind].stone) {
    return;
  }

  const aboard = game.fighters.filter((fighter) => standsAboard(boat, fighter));
  for (const raider of aboard.filter((fighter) => fighter.side === 'enemy')) {
    throwOverboard(game, raider, {
      direction: Math.sign(raider.x - boat.x - boat.width / 2) || 1,
      bonus: 0,
    });
  }

  takeDecks(game, boat);
  Object.assign(boat, { state: 'sinking', sink: 0 });
  game.score += BOAT_WRECK.bonus;
  addFloatText(game, {
    x: boat.x + boat.width / 2,
    y: boat.y - 30,
    text: 'Sunk!',
    color: COLORS.gold,
  });
  shake(game, 3, 12);
  game.io.sfx('crumble', false, { x: boat.x });
}

export function hitRaiderBoat(game, boat) {
  if (isSinking(boat) || boat.cooldown > 0) {
    return;
  }

  boat.hits = (boat.hits ?? 0) + 1;
  boat.cooldown = BOAT_WRECK.cooldown;
  addSparks(game, {
    x: boat.x + boat.width / 2,
    y: boat.y - 4,
    count: 6,
    color: LAKE_COLORS.stake,
    speed: 2,
  });
  if (boat.hits >= (BOAT_KINDS[boat.kind].hits ?? BOAT_WRECK.hits)) {
    sinkRaiderBoat(game, boat);
  } else {
    game.io.sfx('blunt', false, { x: boat.x });
  }
}

export function sinkAway(game, boat) {
  boat.sink += BOAT_WRECK.sinkSpeed;
  if (Math.floor(boat.sink) % 6 === 0) {
    addSparks(game, {
      x: boat.x + boat.width * 0.3,
      y: boat.y - 20,
      count: 1,
      color: LAKE_COLORS.smoke,
      speed: 0.5,
    });
  }

  if (boat.sink >= BOAT_WRECK.under) {
    boat.gone = true;
    addSplash(game, { x: boat.x + boat.width / 2, y: boat.y + 12 });
  }
}
