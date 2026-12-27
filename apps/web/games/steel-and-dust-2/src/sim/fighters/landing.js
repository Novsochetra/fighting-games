import { activeEnd } from '../../data/moves/define-move.js';
import { oweSkill } from '../brains/enemy/kit-turns.js';
import { shake } from '../fx/camera-fx.js';
import { fallingDust, landingDust } from '../fx/landing-dust.js';
import { addDust } from '../fx/particles.js';
import { spawnShockwave } from '../hazards/shockwaves.js';
import { endMove, startMove } from './actions.js';
import { comeToGround } from './hover.js';

function landFromJump(game, fighter, floor) {
  fighter.state = 'idle';
  fighter.airHits = 0;
  fighter.landedAt = fighter.animTime;
  landingDust(game, { x: fighter.x, floor });
  game.io.sfx('land');
}

function landFromAttack(game, fighter, floor) {
  const move = fighter.move;
  fighter.airHits = 0;
  if (move && move.dive) {
    fighter.moveTime = activeEnd(move);
    fighter.vx = 0;
    shake(game, move.shockwave ? 3 : 1, 6);
    fallingDust(game, { x: fighter.x, floor, count: 8 });
    if (move.shockwave) {
      spawnShockwave(game, fighter);
    }

    game.io.sfx(move.shockwave ? 'heavy' : 'land');
  } else if (move && move.aerial) {
    endMove(game, fighter);
    addDust(game, { x: fighter.x, y: floor, count: 3 });
  }
}

// a flier brought down never lies on his back: he goes down on a knee, open for a while (`kneels`, the
// move he does it with), and then takes wing again
function kneel(game, fighter, floor) {
  comeToGround(fighter);
  Object.assign(fighter, { vx: 0, juggleCount: 0, groundBounceUsed: false, wallBounced: false });
  fallingDust(game, { x: fighter.x, floor, count: 10 });
  shake(game, 3, 10);
  game.io.sfx('heavy', false, { x: fighter.x });
  startMove(game, fighter, fighter.def.kneels);
  oweSkill(fighter);
}

function landFromJuggle(game, fighter, floor) {
  if (fighter.def.kneels) {
    kneel(game, fighter, floor);
    return;
  }

  if (fighter.groundBounce && !fighter.groundBounceUsed) {
    Object.assign(fighter, { groundBounceUsed: true, groundBounce: false, vy: -3.4 });
    fighter.vx *= 0.5;
    Object.assign(fighter, { airborne: true, y: floor - 1 });
    shake(game, 2, 6);
    fallingDust(game, { x: fighter.x, floor, count: 10 });
    game.io.sfx('heavy');
    return;
  }

  fighter.state = 'down';
  fighter.stateTime = 0;
  fighter.vx *= 0.4;
  fallingDust(game, { x: fighter.x, floor, count: 8 });
  game.io.sfx('land');
  shake(game, 1, 4);
}

function landKnockedOut(game, fighter, floor) {
  if (fighter.koBounced) {
    fighter.vx = 0;
    return;
  }

  Object.assign(fighter, { koBounced: true, vy: -1.8, airborne: true, y: floor - 1 });
  fallingDust(game, { x: fighter.x, floor, count: 8 });
}

const LANDING_BY_STATE = {
  air: landFromJump,
  attack: landFromAttack,
  juggle: landFromJuggle,
  ko: landKnockedOut,
};

// bounces leave from the surface landed on, so they come down on it again
export function land(game, fighter, floor) {
  const landing = LANDING_BY_STATE[fighter.state];
  if (landing) {
    landing(game, fighter, floor);
  }
}
