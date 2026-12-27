import { FIGHT_TRAILS } from '../../data/fight-trails/index.js';
import { FX_SPRITES, fxLength } from '../../data/fx-sprites.js';
import { WEAPONS } from '../../data/weapons/index.js';
import { heroIdOf, isHero } from '../coop/heroes.js';
import { heroAnimation } from '../hero-animation.js';
import { bodyPoint } from './body-point.js';
import { isSkidding } from './burst-dash.js';
import { moveTrailOf } from './move-trail.js';

// the step of a sweep's strip that shows it whole: it is there as the blow lands
const WHOLE_STEP = 2;

const wholeAt = ({ sprite }) => WHOLE_STEP * FX_SPRITES[sprite].ticks;

// asked of a copy: the ask starts his strip over, and the dust of his strides is timed by that start
const frameNow = (fighter) => heroAnimation({ ...fighter });

function leaveShadow(fighter, { trail, frame }) {
  fighter.afterimages.push({
    x: fighter.x,
    y: fighter.y,
    facing: fighter.facing,
    sprite: frame ?? frameNow(fighter),
    row: WEAPONS[fighter.weapon.id].spriteRow,
    life: trail.shadowLife,
    statue: true,
    crisp: true,
  });
}

// it stays on the limb while he strikes, and whole while a long strike lasts; those of a spin pass on,
// as the next one is on its way
function moveSweep(fighter, sweep) {
  if (fighter.move !== sweep.move) {
    sweep.time++;
    return;
  }

  Object.assign(sweep, bodyPoint(fighter, sweep.at), { facing: fighter.facing });
  if (sweep.passes || !fighter.hitboxActive || sweep.time < wholeAt(sweep)) {
    sweep.time++;
  }
}

function startSweep(fighter, { sprite, turned = false, again, ahead, up }, time) {
  const at = { ahead, up };

  fighter.sweeps.push({
    sprite,
    turned,
    passes: Boolean(again),
    at,
    move: fighter.move,
    time,
    facing: fighter.facing,
    ...bodyPoint(fighter, at),
  });
}

// a blow struck many times over may have a sweep of its own for each of its `turns`, and none after
// the last of them
function startTurn(fighter, sweep, { turn, time }) {
  if (!sweep.turns || sweep.turns[turn]) {
    startSweep(fighter, { ...sweep, ...sweep.turns?.[turn] }, time);
  }
}

// it is whole on the tick the blow strikes, so a quick blow joins it part way
function swing(fighter, sweep) {
  const { move, moveTime } = fighter;
  const lead = Math.min(move.startup, wholeAt(sweep));
  const since = moveTime - (move.startup - lead + 1);
  if (since === 0) {
    startTurn(fighter, sweep, { turn: 0, time: wholeAt(sweep) - lead });
  } else if (fighter.hitboxActive && since % sweep.again === 0) {
    startTurn(fighter, sweep, { turn: since / sweep.again, time: 0 });
  }
}

function trailMove(fighter, trail) {
  const { sweep, shadows, shadowFrame } = moveTrailOf(trail, fighter.move) ?? {};
  if (sweep) {
    swing(fighter, sweep);
  }

  if (shadows && fighter.hitboxActive && fighter.moveTime % trail.shadowEvery === 0) {
    leaveShadow(fighter, { trail, frame: shadowFrame });
  }
}

function trailDash(fighter, { dash, ...trail }) {
  if (!dash || (dash.untilSkid && isSkidding(fighter))) {
    return;
  }

  if (fighter.stateTime % dash.every === 0) {
    leaveShadow(fighter, { trail });
  }
}

const trailOf = (game, fighter) =>
  isHero(game, fighter) ? FIGHT_TRAILS[heroIdOf(game, fighter)] : undefined;

// a hero with a trail of his own leaves none of the plain echoes the others do
export const hasFightTrail = (game, fighter) => Boolean(trailOf(game, fighter));

// its age is counted on the game's clock: the fighter stands still in the hitstop of the blow, and
// the gold flies on
export function burstOnLanding(game, { attacker, move, x, y }) {
  const sprite = moveTrailOf(trailOf(game, attacker), move)?.burst;
  if (sprite) {
    attacker.blowBursts.push({ sprite, x, y, facing: attacker.facing, born: game.tickCount });
  }
}

// only drawn: it lives on the fighter, strikes nothing and draws no random number
export function updateFightTrail(game, fighter) {
  for (const sweep of fighter.sweeps) {
    moveSweep(fighter, sweep);
  }

  fighter.sweeps = fighter.sweeps.filter((sweep) => sweep.time < fxLength(sweep.sprite));

  fighter.blowBursts = fighter.blowBursts.filter(
    ({ sprite, born }) => game.tickCount - born < fxLength(sprite),
  );

  const trail = trailOf(game, fighter);
  if (trail && fighter.state === 'attack') {
    trailMove(fighter, trail);
  } else if (trail && fighter.state === 'dash') {
    trailDash(fighter, trail);
  }
}
