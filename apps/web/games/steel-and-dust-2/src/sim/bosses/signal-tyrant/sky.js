import { COLUMN_AT, SKY } from '../../../data/enemies/signal-tyrant-beats.js';
import { heroNear } from '../../coop/heroes.js';
import { callColumn } from '../../hazards/signal-tyrant-column.js';
import { inside, passes, shareOf } from './duel.js';
import { faceHero, rowAt, standOnFloor } from './place.js';
import { atRest } from './stand.js';

const EDGE = 16;
const CLOSES = 16;
// where the four stand from the hero, the first of them on the spot where the hero is
const PLACES = [0, 1, -1, 2, -2, 3, -3];

export function spotsRound({ duel }, x) {
  const { apart, count } = COLUMN_AT;
  const first = inside(duel, x, EDGE);

  return PLACES.map((place) => first + place * apart)
    .filter((spot) => spot === inside(duel, spot, EDGE))
    .slice(0, count);
}

export function playSky(game, boss, act) {
  const { duel } = boss;
  faceHero(game, boss);
  standOnFloor(game, boss);
  duel.pose = act.age < SKY.over - CLOSES ? ['signal', 0] : atRest(duel);
  duel.fan = shareOf(act, 0, SKY.fan);
  if (passes(act, SKY.fan)) {
    act.spots = spotsRound(boss, heroNear(game, boss.x).x);
    game.io.sfx('tyrantSignal', false, { x: boss.x });
  }

  (act.spots ?? []).forEach((x, i) => {
    if (passes(act, SKY.first + i * SKY.between)) {
      const { warn, burns } = SKY;
      callColumn(game, { x, floor: rowAt(game, x), half: COLUMN_AT.half, warn, burns });
    }
  });
}
