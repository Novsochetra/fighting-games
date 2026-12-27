import { GROUND_Y } from '../../../config.js';
import { WORLD_SIZE } from '../../../data/fx-sprites.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { takeRow } from '../../fighters/hover.js';
import { shake } from '../../fx/camera-fx.js';
import { addLyingDust } from '../../fx/lying-dust.js';
import { currentZone } from '../../stage/mission.js';
import { groundAt } from '../../stage/terrain.js';
import { addBurst } from '../../summons/bursts.js';
import { showEyes } from '../storm-front.js';
import { OUTSIDE } from './room.js';

// where he hangs in the tongue of dust: in from the screen's right side, over the road's line
const HANGS = { in: 88, rise: 52 };
// how high his eye is over his talons with his wings thrown up
const EYE = 84;
// the beat that tears the dust comes as his next move begins; it goes by itself only if he never makes it
const LATE = 8;

// a road with no storm of his has no dust for him to come in: there he flies in over the side
const hasDust = (game) => Boolean(currentZone(game)?.storm);

function hangingPlace(game) {
  const { right } = screenEdges(game);

  return { x: hasDust(game) ? right - HANGS.in : right + OUTSIDE, y: GROUND_Y - HANGS.rise };
}

function goTo(boss, { x, y }) {
  Object.assign(boss, { x, vx: 0, facing: -1 });
  takeRow(boss, y);
}

export function comeInTongue(game, boss, move) {
  goTo(boss, { ...hangingPlace(game), x: screenEdges(game).right + OUTSIDE });
  if (hasDust(game)) {
    game.stormTongue = { from: game.tickCount, tornAt: game.tickCount + move.startup + LATE };
  }
}

export function lightEyes(game, boss, move, time) {
  if (hasDust(game)) {
    const { x, y } = hangingPlace(game);
    showEyes(game, { x, y: y - EYE, ticks: move.startup + LATE - time });
    game.io.sfx('warn', false, { x });
  }
}

export function tearTongue(game, boss) {
  goTo(boss, hangingPlace(game));
  if (game.stormTongue) {
    game.stormTongue.tornAt = game.tickCount;
    game.stormEyes = null;
  }
}

// his wings sweep the stone he comes down on; the `hard` one drives the dust of the floor round it up too
export function landOnStone(game, boss, { lands }) {
  const { x, y } = boss;
  if (!boss.ai.hangs) {
    addBurst(game, { sprite: 'krutDustGrit', x, y, scale: WORLD_SIZE });
    game.io.sfx('land', false, { x });
  }

  if (lands === 'hard') {
    addLyingDust(game, { sprite: 'krutDustRing', x, y: groundAt(game.terrain, x), behind: true });
    shake(game, 4, 14);
    game.io.sfx('heavy', false, { x });
  }
}
