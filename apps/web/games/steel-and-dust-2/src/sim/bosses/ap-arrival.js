import { COLORS } from '../../art/colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { AP_ARRIVAL, AP_HEIGHT } from '../../data/ap.js';
import { easeOutCubic } from '../../lib/math.js';
import { heroNear } from '../coop/heroes.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { lowerFences } from '../hazards/low-fences.js';
import { showBossCard } from '../stage/spawn-enemy.js';
import { groundAt } from '../stage/terrain.js';
import { flyAt, holdStill } from './ap-flight.js';
import { cutRibbon } from './ap-ribbon.js';
import { appearFacing, facePrey } from './ap-turning.js';

const OUT_OF_TREES = -30;
const SWINGS = { wide: 14, rate: 0.045 };
const FROM_MIDDLE = 60;
const CARD_FROM_MIDDLE = 78;

// over the court, on the side away from whoever is there, still dark
function waitInTrees(game, boss) {
  const { left, right } = screenEdges(game);
  lowerFences(game, { left, right });

  const middle = (left + right) / 2;
  const side = heroNear(game, middle).x < middle ? 1 : -1;
  holdStill(boss);
  Object.assign(boss, { x: middle + side * FROM_MIDDLE, y: OUT_OF_TREES });
  boss.ai.comesTo = boss.x;
}

function comeDown(game, boss, since) {
  const share = easeOutCubic(Math.min(1, since / AP_ARRIVAL.comes));
  const to = groundAt(game.terrain, boss.ai.comesTo) - AP_HEIGHT.drift;
  boss.x = boss.ai.comesTo + Math.sin(since * SWINGS.rate) * SWINGS.wide * (1 - share);
  boss.y = OUT_OF_TREES + (to - OUT_OF_TREES) * share;
  facePrey(game, boss);
}

// her name stands on the side of the picture she did not come to, never over her face
function cardAt(game, boss) {
  const middle = VIEW_WIDTH / 2;
  const isLeft = boss.ai.comesTo - game.camera.x < middle;

  return middle + (isLeft ? CARD_FROM_MIDDLE : -CARD_FROM_MIDDLE);
}

export function playArrival(game, boss, move, time) {
  if (time === 0) {
    waitInTrees(game, boss);
  } else if (time === AP_ARRIVAL.hidden) {
    cutRibbon(boss);
    appearFacing(game, boss);
    game.io.sfx('apArrives', false, { x: boss.x });
  }

  // it hangs straight from her chin from its first link on, whatever way she has come by then
  if (time === AP_ARRIVAL.solid) {
    cutRibbon(boss);
  }

  if (time === AP_ARRIVAL.card) {
    boss.shown = true;
    showBossCard(game, boss, { color: COLORS.sand, x: cardAt(game, boss) });
  }

  if (time > AP_ARRIVAL.hidden && time <= AP_ARRIVAL.hidden + AP_ARRIVAL.comes) {
    comeDown(game, boss, time - AP_ARRIVAL.hidden);
  } else if (time > AP_ARRIVAL.hidden) {
    flyAt(boss, AP_HEIGHT.drift);
  }
}
