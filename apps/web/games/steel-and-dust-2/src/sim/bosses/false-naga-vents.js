import { FX_COLORS } from '../../art/fx-colors.js';
import { FALSE_NAGA_POINTS } from '../../data/enemies/false-naga-sheet.js';
import { addSparks } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';
import { pointOn } from './false-naga-points.js';

// a wisp lasts 25 ticks, so one or two of them climb off it at any time
const EVERY = 18;
// as its neck comes down its vents blow off one after the other
const BLOWS = [0, 6, 12];
// its neck lies on the stones so long after a rest begins to count, and nothing blows off it sooner
const LIES_DOWN = 9;
// the last of its steam has blown off this long before it lifts its head
const COLD = 26;
const STEAM_SCALE = 1;

export function steamAt(game, { x, y }, direction = 1, behind = false) {
  addBurst(game, { sprite: 'falseNagaSteam', x, y, scale: STEAM_SCALE, direction, behind });
}

// the tall jet, as high as its neck stands
export function blowOff(game, { x, y }, direction = 1, behind = false) {
  addBurst(game, { sprite: 'falseNagaBlow', x, y, scale: STEAM_SCALE, direction, behind });
}

// low over the stones, away from it: no higher than the chest of whoever stands in it
export function blowFlat(game, { x, y }, direction) {
  addBurst(game, { sprite: 'falseNagaJet', x, y, scale: STEAM_SCALE, direction, behind: false });
}

const restsFor = ({ startup }, time) => time - startup - LIES_DOWN;

export function steamsAt(move, time) {
  const since = restsFor(move, time);
  const isDue = BLOWS.includes(since) || (since >= 0 && since % EVERY === 0);

  return Boolean(move.blowsOff) && isDue && time < move.startup + move.active - COLD;
}

// first all of them, and then one at a time; behind its back, or it would rise into its own steam as it wakes
// or breaks
export function blowSteam(game, boss, move, time) {
  const since = restsFor(move, time);
  const blows = BLOWS.indexOf(since);
  const turn = blows < 0 ? since / EVERY : blows;
  const { steams } = FALSE_NAGA_POINTS;
  const at = pointOn(boss, steams[turn % steams.length]);
  const blow = blows < 0 ? steamAt : blowOff;

  blow(game, at, boss.facing, 'back');
  addSparks(game, { ...at, count: 2, color: FX_COLORS.falseNagaLight, speed: 1.3 });
  if (blows <= 0) {
    game.io.sfx(blows ? 'falseNagaSteam' : 'falseNagaOverheats', false, { x: boss.x });
  }
}
