import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_HEIGHT } from '../../data/ap.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { addSparks } from '../fx/particles.js';
import { groundAt } from '../stage/terrain.js';
import { flyAt } from './ap-flight.js';
import { loose } from './ap-shot.js';

const SPARKS = 16;

function raiseMist(game, boss) {
  const { left, right } = screenEdges(game);
  const x = (left + right) / 2;
  const y = groundAt(game.terrain, x);
  loose(game, boss, { kind: 'apMist', x, y, left, right, owner: boss });
}

// half beaten, she shuts her eyes, and as they open her hair flies up, her light flares and mist
// comes up over the court
export function playTurning(game, boss, move, time) {
  if (time === 0) {
    flyAt(boss, AP_HEIGHT.drift);
  }

  if (time === move.startup) {
    raiseMist(game, boss);
    addSparks(game, { x: boss.x, y: boss.y, count: SPARKS, color: AP_COLORS.pale, speed: 2.6 });
    shake(game, 2, 12);
    game.io.sfx('apTurns', false, { x: boss.x });
  }
}
