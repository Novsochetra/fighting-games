import { COLORS } from '../../art/colors.js';
import { CHARGE_LEVEL1, CHARGE_MAX, CHARGE_TAP, DASH_TICKS } from '../../config.js';
import { randomBetween } from '../../lib/math.js';
import { walkHome } from '../bosses/pair-home.js';
import { commitScore } from '../combat/combo.js';
import { saveFall } from '../stage/checkpoint.js';
import { loseLife } from '../stage/lives.js';
import { shake } from '../fx/camera-fx.js';
import { addSparks } from '../fx/particles.js';
import { updateUlt } from '../ultimates/index.js';
import { jump } from './actions.js';
import { plantBoard } from './board-bearer.js';
import { getupTicks } from './getup-ticks.js';
import { themeOf } from './hero-colors.js';
import { updateAttack } from './attack-state.js';
import { heroFell } from '../coop/falls.js';
import { ownEndOf } from './own-end.js';
import { updateWaking } from '../wall/waking.js';

// a hurt slide can carry a fighter off a ledge, and it must not stand idle in the air
function updateHurt(_game, fighter) {
  if (--fighter.stateTime <= 0) {
    fighter.state = fighter.airborne ? 'air' : 'idle';
  }
}

function updateDown(_game, fighter) {
  fighter.stateTime++;
  if (fighter.stateTime >= (fighter.side === 'player' ? 34 : 44)) {
    fighter.state = 'getup';
    fighter.stateTime = 0;
  }
}

function updateGetup(game, fighter) {
  fighter.stateTime++;
  if (fighter.stateTime < getupTicks(fighter)) {
    return;
  }

  Object.assign(fighter, {
    state: 'idle',
    juggleCount: 0,
    groundBounceUsed: false,
    wallBounced: false,
  });
  if (fighter.side === 'player') {
    fighter.invincible = 50;
  } else {
    fighter.ai.cooldown = Math.max(fighter.ai.cooldown, 30);
    plantBoard(game, fighter);
  }
}

// a run for two has no menu for a fall: the other player fights on meanwhile
function heroLostTheFall(game, hero) {
  if (game.partner) {
    heroFell(game, hero);
    return;
  }

  game.mode = 'over';
  loseLife(game);
  commitScore(game);
  saveFall(game);
}

function updateKnockedOut(game, fighter) {
  if (fighter.resting) {
    walkHome(game, fighter);
    return;
  }

  if (fighter.airborne) {
    return;
  }

  fighter.stateTime++;
  const ownEnd = ownEndOf(fighter);
  if (ownEnd) {
    ownEnd(game, fighter);
    return;
  }

  if (fighter.side === 'enemy' && fighter.stateTime > 70) {
    fighter.removed = true;
  }

  const heroStillIn = fighter.side === 'player' && !fighter.out;
  if (heroStillIn && fighter.stateTime > 80 && game.mode === 'play') {
    heroLostTheFall(game, fighter);
  }
}

// a fast burst that eases down to walking pace, so a dash flows straight into a walk
function updateDash(_game, fighter) {
  fighter.stateTime++;
  const remaining = 1 - Math.min(1, fighter.stateTime / DASH_TICKS);
  fighter.vx = fighter.facing * (1.7 + 3.2 * remaining * remaining);
  if (fighter.airborne && fighter.stateTime < 12) {
    fighter.vy = 0;
  }

  if (fighter.stateTime >= DASH_TICKS) {
    fighter.state = fighter.airborne ? 'air' : 'idle';
  }
}

function updateSquat(game, fighter) {
  if (++fighter.stateTime >= 3) {
    jump(game, fighter, { vy: -5.8, vx: fighter.jumpDirection * 1.7 });
  }
}

function chargeColor(game, fighter, time) {
  if (time >= CHARGE_MAX) {
    return COLORS.gold;
  }

  const theme = themeOf(game, fighter);

  return time >= CHARGE_LEVEL1 ? theme.glow : theme.glowDim;
}

function updateCharge(game, fighter) {
  const time = ++fighter.stateTime;
  if (time === CHARGE_LEVEL1) {
    game.io.sfx('chargeLevel1');
    addSparks(game, { x: fighter.x, y: fighter.y - 20, count: 8, color: COLORS.cyan, speed: 2.4 });
  }

  if (time === CHARGE_MAX) {
    game.io.sfx('chargeMax');
    addSparks(game, { x: fighter.x, y: fighter.y - 20, count: 14, color: COLORS.gold, speed: 3.2 });
    shake(game, 1, 4);
  }

  if (time >= CHARGE_TAP && time % 3 === 0) {
    game.particles.push({
      kind: 'mote',
      x: fighter.x + randomBetween(-10, 10),
      y: fighter.y - randomBetween(0, 8),
      vx: 0,
      vy: -randomBetween(0.6, 1.4),
      life: 22,
      maxLife: 22,
      color: chargeColor(game, fighter, time),
    });
  }
}

const UPDATE_BY_STATE = {
  attack: updateAttack,
  hurt: updateHurt,
  down: updateDown,
  getup: updateGetup,
  ko: updateKnockedOut,
  waking: updateWaking,
  dash: updateDash,
  squat: updateSquat,
  charge: updateCharge,
  ult: updateUlt,
};

export function updateState(game, fighter) {
  const update = UPDATE_BY_STATE[fighter.state];
  if (update) {
    update(game, fighter);
  }

  if (fighter.state !== 'attack') {
    fighter.hitboxActive = false;
  }
}
