import { VIEW_WIDTH } from '../../config.js';
import { fxLength } from '../../data/fx-sprites.js';
import { NIGHT_OF_BLADES } from '../../data/ultimates/night-of-blades.js';
import { clamp } from '../../lib/math.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { addBurst } from '../summons/bursts.js';
import { flashAt, STEP_AT, STORM_AT } from './blades-timing.js';
import { middleOf, sparkAt } from './blow-rush.js';
import { hitEveryTarget, ultTargets } from './common.js';
import { keepThemUp, roadUnder } from './keep-up.js';
import { leaveUltShadow } from './ult-shadows.js';

const { flashes, flashTicks, held: HELD, storm: STORM, cut: CUT, stepOut } = NIGHT_OF_BLADES;
// the next one starts on the last tick of the one before, so the storm never blinks
const STORM_TICKS = fxLength('nightviperStorm') - 1;
// she stays in sight where she cut for a few flashes, so she seems to be in the storm many times over
const GHOST_LIFE = 15;
const PULL_SHARE_PER_TICK = 0.18;

const isFlying = ({ state }) => state === 'juggle';

// round a boss, who keeps his feet on the road, or else in the middle of the screen
export function openStorm(game, player) {
  const { x: left } = game.camera;
  const stands = ultTargets(game).find((target) => target.def?.boss);
  const middle = stands ? stands.x : left + VIEW_WIDTH / 2;

  const { min, max } = arenaBounds(game, player);
  const x = clamp(middle, left + STORM.edge, left + VIEW_WIDTH - STORM.edge);

  Object.assign(player.blowRush, { still: true, middle: { x: clamp(x, min, max) } });
}

export function drawIn(game, player, time) {
  const { middle } = player.blowRush;
  const flying = ultTargets(game).filter(isFlying);
  flying.forEach((target, index) => {
    const { min, max } = arenaBounds(game, target);
    const aside = clamp((index - (flying.length - 1) / 2) * HELD.apart, -HELD.widest, HELD.widest);
    const up = HELD.up + (index % 2 ? HELD.step : 0) + Math.sin(time + index * 2) * HELD.sway;

    target.x = clamp(target.x + (middle.x + aside - target.x) * PULL_SHARE_PER_TICK, min, max);
    target.y += (roadUnder(game, target) - up - target.y) * PULL_SHARE_PER_TICK;
  });

  keepThemUp(game);
}

function placeAt(game, player, { beside, up }) {
  const { min, max } = arenaBounds(game, player);
  const { x } = player.blowRush.middle;
  player.x = clamp(x + beside, min, max);
  player.y = roadUnder(game, player) - up;
  player.facing = player.x < x ? 1 : -1;
}

function flash(game, player, index) {
  if (index > 0) {
    leaveUltShadow(player, { sprite: flashes[index - 1].sprite, life: GHOST_LIFE });
  }

  placeAt(game, player, flashes[index]);
  hitEveryTarget(game, player, CUT);
  const targets = ultTargets(game);
  if (targets.length) {
    sparkAt(game, player, middleOf(targets[index % targets.length]));
  }

  shake(game, 2, 6);
}

export function blowStorm(game, player, time) {
  if ((time - STORM_AT) % STORM_TICKS === 0) {
    const { x } = player.blowRush.middle;
    addBurst(game, { sprite: 'nightviperStorm', x, y: roadUnder(game, { x }) - STORM.up });
  }
}

export function storm(game, player, time) {
  if ((time - STORM_AT) % flashTicks === 0) {
    flash(game, player, flashAt(time));
  }

  blowStorm(game, player, time);
  drawIn(game, player, time);
}

export function crossSwords(game, player, time) {
  if (time === STEP_AT) {
    const { x } = player.blowRush.middle;
    const roomierSide = x < game.camera.x + VIEW_WIDTH / 2 ? 1 : -1;
    placeAt(game, player, { beside: roomierSide * stepOut, up: 0 });
    game.io.sfx('heavyNightviperCharge');
  }

  blowStorm(game, player, time);
  drawIn(game, player, time);
}

export function burstOpen(game, player) {
  const { x } = player.blowRush.middle;
  addBurst(game, { sprite: 'nightviperBurst', x, y: roadUnder(game, { x }) - STORM.up });
}
