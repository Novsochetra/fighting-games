import { BOSS_KITS } from '../../../data/enemies/boss-kits/index.js';
import { thinkGravityWarden } from '../../bosses/gravity-warden/think.js';
import { thinkSiegeBrute } from '../../bosses/siege-brute/think.js';
import { thinkPrismHunter } from '../../bosses/prism-hunter/think.js';
import { thinkSignalTyrant } from '../../bosses/signal-tyrant/think.js';
import { thinkAp } from './ap.js';
import { startMove } from '../../fighters/actions.js';
import { thinkHiveTitan } from '../../bosses/hive-titan/think.js';
import { thinkPressureKing } from '../../bosses/pressure-king/think.js';
import { thinkByBeats } from './boss-beats.js';
import { thinkKitBoss } from './boss-kit.js';
import { standStill, walk } from './movement.js';
import { heroNear } from '../../coop/heroes.js';
import { holdAtDeckEnd } from '../../stage/boss-deck.js';

const OWN_BRAINS = {
  ap: thinkAp,
  falseNaga: thinkByBeats,
  warden: thinkGravityWarden,
  tyrant: thinkSignalTyrant,
  pressureKing: thinkPressureKing,
  siegeBrute: thinkSiegeBrute,
  prismHunter: thinkPrismHunter,
};

function chooseAttack(game, boss, distance) {
  if (distance < 46) {
    startMove(game, boss, Math.random() < 0.55 ? 'swipe' : 'slam');
  } else if (distance > 90 && Math.random() < 0.05) {
    startMove(game, boss, 'charge');
  } else {
    walk(boss, 1, 1);
    if (distance < 70 && Math.random() < 0.02) {
      startMove(game, boss, 'slam');
    }
  }
}

export function thinkBoss(game, boss, distance) {
  if (boss.def.apart) {
    thinkHiveTitan(game, boss);

    return;
  }

  const kit = BOSS_KITS[boss.kind];
  if (kit) {
    const think = OWN_BRAINS[boss.kind] ?? thinkKitBoss;
    think(game, boss, { kit, distance });
    holdAtDeckEnd(game, boss);

    return;
  }

  if (boss.ai.cooldown > 0) {
    if (distance > 42) {
      walk(boss, 1, 1);
    } else {
      standStill(boss);
    }

    return;
  }

  const player = heroNear(game, boss.x);
  if (player.state === 'down' || player.state === 'getup') {
    standStill(boss);
    return;
  }

  chooseAttack(game, boss, distance);
}
