import { PRESSURE, STEAM_AT } from '../../../data/enemies/pressure-king-beats.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { openJoint } from '../../hazards/pressure-king-steam.js';
import { passes, shareOf } from '../duel-acts.js';
import { dockOf } from './duel.js';
import { floorAt } from './place.js';
import { breathe } from './walk.js';

const SHUTS_IN = 14;

const isSwollen = ({ age, lasts }) => age >= PRESSURE.swells && age < lasts;

// the joints of the dock let go one after another from the end that is farther from the hero, so each in its turn
// drives him onto one that is done
function openJoints(game, boss, act) {
  const { duel } = boss;
  const wide = (duel.right - duel.left) / STEAM_AT.joints;
  const isFromLeft = heroNear(game, boss.x).x > duel.middle;
  const every = duel.roused ? PRESSURE.soon : PRESSURE.every;
  for (let i = 0; i < STEAM_AT.joints; i++) {
    const at = isFromLeft ? i : STEAM_AT.joints - 1 - i;
    const x = duel.left + wide * (at + 0.5);
    openJoint(game, {
      ...{ x, floor: floorAt(game, x), blowsIn: PRESSURE.first + i * every },
      ...{ direction: isFromLeft ? -1 : 1, dock: dockOf(boss) },
    });
  }

  act.lasts = PRESSURE.first + (STEAM_AT.joints - 1) * every + PRESSURE.blows;
}

export function playPressure(game, boss, act) {
  const { duel } = boss;
  if (act.age === 0) {
    openJoints(game, boss, act);
  }

  duel.pose = isSwollen(act) ? ['pressure', 0] : breathe(duel);
  duel.burns = shareOf(act, PRESSURE.swells, PRESSURE.first);
  if (passes(act, PRESSURE.swells)) {
    shake(game, 2, 20);
    game.io.sfx('kingSwells', false, { x: boss.x });
  }

  if (isSwollen(act)) {
    duel.aside = Math.floor(act.age / 2) % 2;
    duel.steams = Math.min(duel.burns, 1 - shareOf(act, act.lasts - SHUTS_IN, act.lasts));
  }
}
