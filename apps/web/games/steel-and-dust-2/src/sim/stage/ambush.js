import { BURROW, DROP } from '../../data/ambush.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { onScreen, screenEdges } from '../fighters/arena-bounds.js';
import { sendAboard, yetToBoard } from '../gallop/climbers.js';
import { markDrop } from '../hazards/drop-marks.js';
import { launchRaiderBoat } from '../hazards/raider-boat-launch.js';
import { boardBridgeBoat, crewsAfloat } from '../hazards/bridge-boats.js';
import { burrowAt } from '../hazards/mounds.js';
import { coverTaken, hideBehind, hidersWaiting } from '../hazards/covers.js';
import { lurkBy } from '../hazards/lurkers.js';
import { findPerch, perchesOf, perchX } from '../hazards/drop-perches.js';
import { overFooting } from '../hazards/flood-shore.js';
import { nextTurn, perchesTaken } from '../hazards/perch-turns.js';
import { spawnEnemy } from './spawn-enemy.js';
import { leadHero } from '../coop/heroes.js';

const DROP_MARGIN = 18;
// in gaps from the hero: beside them on either side, then right on top of them (dodge it), then
// further out
const DROP_SPOTS = [-1, 1, 0, -2, 2];

// where the `slot`-th raider of a wave drops, round the hero wherever they stand
export function dropSpot(game, slot) {
  const gaps = DROP_SPOTS[slot % DROP_SPOTS.length];

  return overFooting(game, onScreen(game, leadHero(game).x + gaps * DROP.gap, DROP_MARGIN));
}

// where the `slot`-th raider of a wave digs in, at the screen's edges in turn
export function burrowSpot(game, slot) {
  const { left, right } = screenEdges(game);

  return overFooting(game, slot % 2 ? right - BURROW.inset : left + BURROW.inset);
}

// a road with perches has its raiders wait on the place nearest their spot with room for them,
// or wait their turn on one taken; with none in sight they walk in as any raider does
function dropIn(game, { kind, slot }) {
  const x = dropSpot(game, slot);

  if (!perchesOf(game)) {
    markDrop(game, { kind, x });
    return;
  }

  const perch = findPerch(game, x, perchesTaken(game));
  const turn = perch ? { perch, delay: 0 } : nextTurn(game, x);

  if (turn) {
    markDrop(game, { kind, x: perchX(game, turn.perch), ...turn });
  } else {
    spawnEnemy(game, kind, slot % 2 ? 1 : -1);
  }
}

// a hiding wave's first raider is already behind its cover, since the road began (covers.js), or
// hides there now; the rest of it, or one who finds his cover taken, walks in
function hideIn(game, { kind, slot, side, cover, tell }) {
  if (slot === 0 && coverTaken(game, cover)) {
    return;
  }

  if (slot > 0 || !hideBehind(game, { kind, cover, tell })) {
    spawnEnemy(game, kind, side);
  }
}

function surfaceIn(game, { kind, side, spots }) {
  if (!ENEMY_TYPES[kind].dives || !lurkBy(game, { kind, spots })) {
    spawnEnemy(game, kind, side);
  }
}

function boardFromLake(game, { kind, side, boat }) {
  if (!sendAboard(game, kind)) {
    launchRaiderBoat(game, { kind, side, boat });
  }
}

// a wave that digs in where most of the road is stone names its `earth`, stretches of the road: its raiders
// keep to the one nearest the hero
function earthNear(game, earth) {
  const { x } = leadHero(game);
  const gap = ([from, to]) => Math.max(from - x, x - to, 0);

  return earth?.reduce((best, span) => (gap(span) < gap(best) ? span : best));
}

export function startAmbush(game, raider) {
  const { kind, ambush, slot, side, cover, tell, spots, boat, earth } = raider;
  if (ambush === 'surface') {
    surfaceIn(game, { kind, side, spots });
  } else if (ambush === 'hide') {
    hideIn(game, { kind, slot, side, cover, tell });
  } else if (ambush === 'drop') {
    dropIn(game, { kind, slot });
  } else if (ambush === 'boat') {
    boardFromLake(game, { kind, side, boat });
  } else if (ambush === 'berth') {
    boardBridgeBoat(game, { kind, slot, side, spots, boat });
  } else {
    burrowAt(game, { kind, x: burrowSpot(game, slot), earth: earthNear(game, earth) });
  }
}

const isWaiting = (shot) =>
  (shot.kind === 'dropMark' && !shot.raider) ||
  (shot.kind === 'mound' && !shot.eruptAt) ||
  (shot.kind === 'lurker' && !shot.raider);

// raiders still in the trees, under the sand or the water, or behind a cover
export function pendingAmbushes(game) {
  const onRoad = game.projectiles.filter(isWaiting).length + hidersWaiting(game);

  return onRoad + yetToBoard(game) + crewsAfloat(game);
}
