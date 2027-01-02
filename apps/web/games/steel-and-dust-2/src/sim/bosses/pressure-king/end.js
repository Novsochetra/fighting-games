import { COLORS } from '../../../art/colors.js';
import { KING_COLORS } from '../../../art/king-colors.js';
import { END } from '../../../data/enemies/pressure-king-beats.js';
import { kingSpots } from '../../../data/enemies/pressure-king-spots.js';
import { shareOver } from '../../../lib/math.js';
import { bodyPoint } from '../../fighters/body-point.js';
import { shake } from '../../fx/camera-fx.js';
import { addRing, showBanner } from '../../fx/effects.js';
import { drainFlood } from '../../hazards/pressure-king-flood.js';
import { releaseLoot } from '../../items/held-loot.js';
import { beginTick, duelOf } from './duel.js';
import { bits, hotSparks, pound, puff } from './dust.js';
import { breakOff, dropLoose } from './loose.js';
import { pilotAt } from './pilot.js';
import { floorAt, nearestStand } from './place.js';

const SEATED = ['ko', 1];
const BURSTS_EVERY = 7;
const PUFFS_EVERY = 12;
const SMOKES_EVERY = 20;
// what falls off him as he sits down: the window's own frame first
const WRECK = [
  { frame: 2, at: [18, 80] },
  { frame: 1, at: [30, 60] },
  { frame: 4, at: [4, 92] },
  { frame: 3, at: [-20, 50] },
];

function stop(game, boss, duel) {
  boss.y = floorAt(game, boss.x);
  Object.assign(duel, { acts: [], isHidden: false });
  drainFlood(game);
  game.projectiles = game.projectiles.filter(
    ({ side, kind }) => side !== 'enemy' || kind === 'kingFlood',
  );
  game.io.sfx('kingStops', false, { x: boss.x });
}

function burstApart(game, boss, time) {
  if (time % BURSTS_EVERY === 0) {
    const [ahead, up] = kingSpots(['ko', 0]).window;
    const aside = ((time / BURSTS_EVERY) % 3) * 22 - 22;
    hotSparks(game, { ...bodyPoint(boss, { ahead: ahead + aside, up: up - aside }), count: 12 });
    shake(game, 3, 8);
    game.io.sfx('kingBreaks', false, { x: boss.x });
  }
}

function sitDown(game, boss) {
  pound(game, { x: boss.x, floor: boss.y }, { half: 60, force: 8 });
  bits(game, { x: boss.x, y: boss.y - 70, count: 14, spread: 26, up: 3, of: 'chips' });
  WRECK.forEach((plate) => breakOff(game, boss, { ...plate, throws: 2 }));
  game.io.sfx('kingSits', false, { x: boss.x });
}

const smoke = (game, boss) => puff(game, bodyPoint(boss, { ahead: -40, up: 130 }));

const PILOT_SOUNDS = [
  [END.peeks, 'kingPeeks'],
  [END.hops, 'kingHops'],
  [END.runs, 'kingRuns'],
  [END.fist, 'kingScolds'],
  [END.fist + 22, 'kingScolds'],
  [END.bubble, 'kingBubble'],
  [END.flies, 'kingFliesOff'],
];

function followPilot(game, boss, time) {
  const { duel } = boss;
  duel.pilot = pilotAt(boss, time);
  const sound = PILOT_SOUNDS.find(([beat]) => beat === time);
  if (sound) {
    game.io.sfx(sound[1], false, { x: duel.pilot?.x ?? boss.x });
  }

  if (time === END.bubble) {
    addRing(game, { x: duel.pilot.x, y: duel.pilot.y, color: KING_COLORS.charge });
  }

  if (time > END.flies && duel.pilot && time % PUFFS_EVERY === 0) {
    puff(game, { x: duel.pilot.x, y: duel.pilot.y + 24 });
  }
}

function tell(game, boss, time) {
  if (time === END.told) {
    const { banner: text } = boss.def.yields;
    showBanner(game, { text, color: COLORS.gold, time: 110, low: true });
  }

  if (time === END.loot) {
    releaseLoot(game, boss);
  }
}

// the storm over the dock holds till the small one is on his way
export const isStormGoing = (boss) =>
  boss?.def?.yields?.ends === 'king' &&
  boss.yielding?.phase === 'ends' &&
  boss.yielding.time < END.breaks;

function playEnd(game, boss, time) {
  const { duel } = boss;
  duel.pose = time < END.sits ? ['ko', 0] : SEATED;
  duel.burns = time < END.sits ? 1 : 0;
  duel.lamps = time < END.sits && time % 6 < 4 ? 'all' : 'none';
  duel.cools = 1 - shareOver([END.sits, END.peeks], time);
  if (time < END.sits) {
    burstApart(game, boss, time);
  } else if (time % SMOKES_EVERY === 0) {
    smoke(game, boss);
  }

  if (time === END.sits) {
    sitDown(game, boss);
  }

  followPilot(game, boss, time);
  tell(game, boss, time);
}

export function endOfKing(game, boss) {
  const { yielding } = boss;
  const duel = duelOf(game, boss);
  if (yielding.phase === 'rest') {
    yielding.time++;
    return;
  }

  const { time } = yielding;
  if (time === 0) {
    boss.x = nearestStand(duel, boss.x);
    stop(game, boss, duel);
  }

  beginTick(duel);
  playEnd(game, boss, time);
  dropLoose(game, boss);
  yielding.time++;
  if (yielding.time >= END.rest) {
    Object.assign(yielding, { phase: 'rest', time: 0 });
  }
}
