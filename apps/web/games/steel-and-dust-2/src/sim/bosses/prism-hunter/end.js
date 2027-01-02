import { COLORS } from '../../../art/colors.js';
import { END } from '../../../data/enemies/prism-hunter-beats.js';
import { shareOver } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { showBanner } from '../../fx/effects.js';
import { releaseLoot } from '../../items/held-loot.js';
import { addBurst } from '../../summons/bursts.js';
import { stoneChips, lightChips } from './chips.js';
import { beginTick, duelOf } from './duel.js';
import { crackMirror, moveMirrors } from './mirrors.js';
import { keepInside, standOnFloor } from './place.js';
import { dropPlate, movePlates } from './plates.js';

const SHAKES_BEFORE = 14;
const CRACKS_BEFORE = 12;

function poseAt(time) {
  if (time < END.struck) {
    return ['leap', 0];
  }

  return time < END.falls ? ['kneel', 0] : ['ko', 0];
}

function stop(game, boss, duel) {
  Object.assign(duel, { acts: [], above: 0, returned: null, shakes: false, plates: [] });
  boss.parts = null;
  boss.x = keepInside(duel, boss.x);
  for (const mirror of duel.mirrors) {
    mirror.state = mirror.state === 'hangs' ? 'hangs' : 'gone';
  }

  game.projectiles = game.projectiles.filter(({ side }) => side !== 'enemy');
  game.floaters = [];
  addBurst(game, { sprite: 'hunterCry', x: boss.x, y: boss.y - 60, behind: true });
  lightChips(game, { x: boss.x, y: boss.y - 70, count: 20, spread: 20, up: 3 });
  game.io.sfx('hunterStops', false, { x: boss.x });
}

function loseMirrors(game, { duel }, time) {
  END.mirrors.forEach((beat, i) => {
    const mirror = duel.mirrors[i];
    if (mirror.state !== 'hangs') {
      return;
    }

    mirror.trembles = time > beat - SHAKES_BEFORE;
    if (time === beat - CRACKS_BEFORE) {
      crackMirror(game, mirror);
    }

    if (time === beat) {
      Object.assign(mirror, { state: 'falls', vy: 0 });
    }
  });
}

function fall(game, boss, time) {
  if (time === END.falls) {
    addBurst(game, { sprite: 'hunterLands', x: boss.x, y: boss.y });
    stoneChips(game, { x: boss.x, y: boss.y, count: 18, spread: 46, up: 3 });
    shake(game, 6, 30);
    game.io.sfx('hunterDies', false, { x: boss.x });
  }

  END.plates.forEach((beat, i) => {
    if (time === beat) {
      dropPlate(game, boss, i);
    }
  });
}

function goDark(game, { duel, x }, time) {
  duel.shipLight = 1 - shareOver(END.dark, time);
  duel.stars = shareOver(END.stars, time);
  if (time === END.dark[0]) {
    game.io.sfx('hunterShipDark', false, { x });
  }
}

function tell(game, boss, time) {
  if (time === END.told) {
    showBanner(game, { text: boss.def.yields.banner, color: COLORS.gold, time: 110, low: true });
  }

  if (time === END.loot) {
    releaseLoot(game, boss);
  }
}

export function endOfHunter(game, boss) {
  const { yielding } = boss;
  if (yielding.phase === 'rest') {
    yielding.time++;
    return;
  }

  const { time } = yielding;
  const duel = duelOf(game, boss);
  beginTick(game, duel);
  if (time === 0) {
    stop(game, boss, duel);
  }

  duel.pose = poseAt(time);
  standOnFloor(game, boss);
  loseMirrors(game, boss, time);
  moveMirrors(game, boss);
  fall(game, boss, time);
  movePlates(game, boss);
  goDark(game, boss, time);
  tell(game, boss, time);
  yielding.time++;
  if (yielding.time >= END.rest) {
    Object.assign(yielding, { phase: 'rest', time: 0 });
  }
}
