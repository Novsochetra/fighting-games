import { KING_COLORS } from '../../../art/king-colors.js';
import { VENT, WAKE } from '../../../data/enemies/pressure-king-beats.js';
import { kingSpots } from '../../../data/enemies/pressure-king-spots.js';
import { bodyPoint } from '../../fighters/body-point.js';
import { shake } from '../../fx/camera-fx.js';
import { addRing } from '../../fx/effects.js';
import { showBossCard } from '../../stage/spawn-enemy.js';
import { passes, shareOf } from '../duel-acts.js';
import { hotSparks, pound, puff } from './dust.js';
import { breakOff } from './loose.js';
import { facingHero, floorAt, standsOf } from './place.js';
import { breathe } from './walk.js';

const SHUTS_IN = 14;
const FLASH = 9;
const DARK = 0.5;
// where the moss sits on him, [ahead, up], and where his clamps are
const MOSS = [
  [-26, 128],
  [-50, 126],
  [6, 112],
  [52, 66],
  [-54, 70],
];
const CLAMPS = [
  [40, 20],
  [-44, 20],
];
// what comes off him at half of his strength
const PLATES = [
  { frame: 0, at: [42, 92] },
  { frame: 2, at: [-28, 108] },
  { frame: 5, at: [-46, 58] },
  { frame: 3, at: [21, 40] },
];

function poseOf(duel, { age }) {
  if (age < WAKE.crouches) {
    return ['asleep', 0];
  }

  if (age < WAKE.stands) {
    return ['drill', 0];
  }

  return age >= WAKE.named && age < WAKE.calms ? ['claw', 0] : breathe(duel);
}

// out of the dark by the lightning alone
function flashUp(game, { duel }, act) {
  WAKE.bolts.forEach((bolt, i) => {
    if (passes(act, bolt)) {
      game.flashTime = FLASH - i * 3;
      shake(game, 2, 16);
      game.io.sfx('kingThunder', false, { x: duel.middle, vol: 1 - i * 0.2 });
    }
  });
}

function lightUp(game, boss, { age, last }) {
  const { duel } = boss;
  if (age >= WAKE.crouches) {
    return;
  }

  const eyes = WAKE.eyes.filter((beat) => age >= beat).length;
  duel.lamps = { belly: age >= WAKE.belly, eyes };
  if (passes({ age, last }, WAKE.belly)) {
    game.io.sfx('kingLamp', false, { x: boss.x });
  }

  if (WAKE.eyes.some((beat) => passes({ age, last }, beat))) {
    game.io.sfx('kingEyes', false, { x: boss.x });
  }
}

function standUp(game, boss, act) {
  WAKE.clamps.forEach((beat, i) => {
    if (passes(act, beat)) {
      const [ahead, up] = CLAMPS[i];
      const at = bodyPoint(boss, { ahead, up });
      hotSparks(game, { ...at, count: 12 });
      puff(game, at);
      shake(game, 2, 10);
      game.io.sfx('kingClamp', false, { x: at.x });
    }
  });

  if (passes(act, WAKE.crouches)) {
    MOSS.forEach((at) => breakOff(game, boss, { name: 'kingMoss', at, throws: 1 }));
    shake(game, 4, 30);
    game.io.sfx('kingStands', false, { x: boss.x });
  }

  if (passes(act, WAKE.stands)) {
    pound(game, { x: boss.x, floor: boss.y }, { half: 50, force: 4 });
  }
}

export function roar(game, boss) {
  const [ahead, up] = kingSpots(boss.duel.pose).window;
  const at = bodyPoint(boss, { ahead, up });
  addRing(game, { ...at, color: KING_COLORS.glow, big: true });
  shake(game, 5, 34);
  game.io.sfx('kingRoars', false, { x: boss.x });
}

export function playWake(game, boss, act) {
  const { duel } = boss;
  if (act.age === 0) {
    const [, , right] = standsOf(duel);
    Object.assign(boss, { x: right, y: floorAt(game, right), facing: -1 });
  }

  duel.pose = poseOf(duel, act);
  duel.isHidden = act.age < WAKE.bolts[0];
  duel.dims = DARK * (1 - shareOf(act, WAKE.crouches, WAKE.named));
  flashUp(game, boss, act);
  lightUp(game, boss, act);
  standUp(game, boss, act);
  if (passes(act, WAKE.named)) {
    duel.pose = ['claw', 0];
    boss.shown = true;
    showBossCard(game, boss);
    roar(game, boss);
  }

  if (act.age >= WAKE.named && act.age < WAKE.calms) {
    duel.burns = 1;
  }
}

// at half of his strength he blows off steam, plates and all, and is quicker after
export function playVent(game, boss, act) {
  const { duel } = boss;
  if (act.age === 0) {
    boss.facing = facingHero(game, boss);
  }

  const isSwollen = act.age >= VENT.swells && act.age < VENT.shuts;
  duel.pose = isSwollen ? ['pressure', 0] : breathe(duel);
  duel.burns = shareOf(act, 0, VENT.vents);
  duel.aside = isSwollen ? Math.floor(act.age / 2) % 2 : 0;
  duel.steams = act.age < VENT.vents ? 0.3 : 1 - shareOf(act, VENT.shuts - SHUTS_IN, VENT.shuts);
  if (passes(act, VENT.vents)) {
    PLATES.forEach((plate) => breakOff(game, boss, { ...plate, throws: 2.4 }));
    roar(game, boss);
  }
}
