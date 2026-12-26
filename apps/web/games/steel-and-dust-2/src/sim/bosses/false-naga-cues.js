import { FX_COLORS } from '../../art/fx-colors.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { shake } from '../fx/camera-fx.js';
import { addSparks } from '../fx/particles.js';
import { markShots, shotsLeaveAt, spit } from '../hazards/false-naga-shots.js';
import { callDrones, turnToDrones } from '../hazards/false-naga-drones.js';
import { markColumns, markSpouts, roundAt, spoutsAt } from '../hazards/false-naga-columns.js';
import { carrySlabsOff } from '../hazards/false-naga-stones.js';
import { slapWater, turnToRoom } from '../hazards/false-naga-wave.js';
import { leanOn, throwBack, wakeWhenDue } from './false-naga-rest.js';
import { leapOver } from './false-naga-leap.js';
import { spotBefore, stonesOf } from './false-naga-bank.js';
import { rowAt } from './false-naga-places.js';
import { AIMS_AT_MOST, aimBite, isAimed, takeShorter } from './false-naga-bite.js';
import { pointOn } from './false-naga-points.js';
import { drawnAt } from './false-naga-seat.js';
import { boil, circle, glide, goUnder, settleTo, sinkTo } from './false-naga-swim.js';
import { swellBefore } from './false-naga-swell.js';
import { blowSteam, steamsAt } from './false-naga-vents.js';
import { poolSplash } from './false-naga-water.js';

const during = (field) => (move, time) =>
  Boolean(move[field]) && time >= move[field].from && time <= move[field].until;

const isOver = (move, time) => !move.depth || time > move.depth[move.depth.length - 1][0];

const settles = (move, time) => move.sinks !== undefined && !move.leant && isOver(move, time);

// `sinks` is told from the row of the stones before it: in the open pool it stands lower than the paving
// already, and higher than the bank
function settle(game, boss, move, time) {
  const lower = rowAt(game, boss.x) - stonesOf(game, boss).row;
  const isDone = time >= activeEnd(move);
  settleTo(game, boss, isDone ? 0 : Math.max(0, move.sinks - lower), {
    ...(move.slaps && { x: spotBefore(game, boss) }),
    ...(move.teeth && !isDone && { x: aimBite(game, boss, move, time), most: AIMS_AT_MOST }),
  });
}

// every blow is heard before it lands: `sounds` of a move is a list of [tick, sound]
const heardAt = ({ sounds }, time) => sounds?.find(([at]) => at === time)?.[1];

function sound(game, boss, move, time) {
  game.io.sfx(heardAt(move, time), false, { x: boss.x });
}

const TIP = 8;
const BITES_AT = 18;

function snapShut(game, boss, { teeth }) {
  const { x, y } = pointOn(boss, { ahead: teeth + TIP, up: BITES_AT });
  addSparks(game, { x, y, count: 4, color: FX_COLORS.falseNagaSpark, speed: 2 });
  shake(game, 2, 6);
}

// the pool is thrown up round its tail as it comes through behind it
const TAIL_BEHIND = 30;

function breakOut(game, boss) {
  const { x, facing } = drawnAt(boss);
  poolSplash(game, x - facing * TAIL_BEHIND, { scale: 0.6, vol: 0.5 });
}

// before it rests it needs room for its neck on the stones, as it does for its blades
const turnsToRoom = (move, time) => time === 1 && Boolean(move.slaps || move.leant);

// the False Naga's beats, read with the other bosses' in move-cues.js
export const FALSE_NAGA_CUES = [
  [(move, time) => Boolean(heardAt(move, time)), sound],
  [(move, time) => time === move.enters, goUnder],
  [during('glides'), glide],
  [during('circles'), circle],
  [during('boils'), boil],
  [during('swells'), swellBefore],
  [(move) => Boolean(move.leaps), leapOver],
  [(move, time) => Boolean(move.depth) && !isOver(move, time - 1), sinkTo],
  [settles, settle],
  [turnsToRoom, turnToRoom],
  [(move) => Boolean(move.leant), leanOn],
  [steamsAt, blowSteam],
  [(move) => Boolean(move.leant), wakeWhenDue],
  [isAimed, takeShorter],
  [(move, time) => time === move.snaps, snapShut],
  [(move, time) => time === move.throwsBack, throwBack],
  [spoutsAt, markSpouts],
  [(move, time) => time === move.breaksOut, breakOut],
  [(move, time) => time === move.slaps, slapWater],
  [(move, time) => time === move.bolts?.marksAt, markShots],
  [shotsLeaveAt, spit],
  [(move, time) => time === move.turnsAt, turnToDrones],
  [(move, time) => time === move.drones?.at, callDrones],
  [(move, time) => time === move.takesSlabs, carrySlabsOff],
  [
    (move, time) => roundAt(move, time) >= 0,
    (game, boss, move, time) => markColumns(game, boss, move, roundAt(move, time)),
  ],
];
