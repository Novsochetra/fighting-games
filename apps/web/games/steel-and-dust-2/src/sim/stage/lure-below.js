import { LURE_BELOW } from '../../data/lure.js';
import { clamp, smoothstep } from '../../lib/math.js';
import { heroesOf, inFight } from '../coop/heroes.js';
import { herHero } from './lure-path.js';
import { goAtPace } from './lure-steer.js';

export const createLuresBelow = (bays = []) =>
  bays.map((bay) => ({
    ...bay,
    seen: false,
    time: 0,
    x: bay.from + LURE_BELOW.inset,
    vx: 0,
    heading: 0,
    streams: false,
  }));

const isOver = (bay, hero) => bay.y - hero.y >= LURE_BELOW.over;

const looksIn = (bay, hero) =>
  !hero.airborne &&
  hero.x >= bay.from - LURE_BELOW.edge &&
  hero.x <= bay.to + LURE_BELOW.edge &&
  isOver(bay, hero);

// it waits for him so far on, hurries as he comes near, and flees one who has come down to it
function wantedPace(bay, hero) {
  const { lead, drift, keepsUp, lingers, slowsFrom } = LURE_BELOW;
  if (!isOver(bay, hero)) {
    return keepsUp;
  }

  const behind = lead - (bay.x - hero.x);
  const wanted = drift * smoothstep(behind / 12) + keepsUp * smoothstep(behind / lead);
  const nearWall = clamp((bay.to - bay.x) / slowsFrom, 0, 1);

  return Math.min(wanted, lingers + (keepsUp - lingers) * nearWall ** 2);
}

// far down in a bay the light goes by once, before the first hero to come over it
export function updateLuresBelow(game) {
  for (const bay of game.luresBelow) {
    if (bay.seen && bay.x < bay.to) {
      bay.time++;
      goAtPace(bay, wantedPace(bay, herHero(game)));
    } else if (!bay.seen && bay.zone === game.stage.zoneIndex) {
      bay.seen = heroesOf(game).some((hero) => inFight(hero) && looksIn(bay, hero));
    }
  }
}
