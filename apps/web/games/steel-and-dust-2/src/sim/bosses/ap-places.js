import { AP_HEIGHT, AP_LASH, AP_LIGHTS, AP_SWOOP } from '../../data/ap.js';
import { clamp } from '../../lib/math.js';
import { arenaBounds, screenEdges } from '../fighters/arena-bounds.js';
import { floorBelow, groundAt } from '../stage/terrain.js';
import { roofOver } from './ap-path.js';
import { sideOf } from './ap-prey.js';
import { thicketNear, thicketsBetween } from './ap-thorns.js';

const STEP = 10;
const CLEAR = 16;
const FAR = 104;
const UP_ON_LEDGE = 24;

const isOnLedge = ({ terrain }, { x, y }) =>
  floorBelow(terrain, x, y) < groundAt(terrain, x) - UP_ON_LEDGE;

// up on a ledge her prey draws her over the tops of the canes
const isThorny = (game, x, prey) =>
  !isOnLedge(game, prey) && thicketsBetween(game, x, prey.x).length > 0;

// under a lintel only thorns draw her in low (ap-path.js), and torn a short while ago she minds them
function comesBy(game, boss, prey) {
  const isUnderRoof = Boolean(roofOver(game.terrain, prey));

  return (x) => {
    const thorny = isThorny(game, x, prey);

    return thorny ? !boss.ai.wary : !isUnderRoof;
  };
}

export function swoopRoom(game, spare = 0) {
  const { left, right } = screenEdges(game);
  const margin = AP_SWOOP.inside + spare;

  return { min: left + margin, max: right - margin };
}

function startOn(game, { prey, side, comes }) {
  const { min, max } = swoopRoom(game, AP_SWOOP.draws);
  const [near, far] = AP_SWOOP.gap;
  for (let gap = far; gap >= near; gap -= STEP) {
    const x = prey.x + side * gap;
    if (x >= min && x <= max && !thicketNear(game, x, CLEAR) && comes(x)) {
      return { x };
    }
  }

  return null;
}

// she comes from the side she is on, as far out as she can, and from the other if there is no way to
// come from hers; so a hero with thorns between them has her on the thorns. null if there is neither
export function swoopStart(game, boss, prey) {
  const comes = comesBy(game, boss, prey);
  const mine = sideOf(boss, prey);

  return startOn(game, { prey, side: mine, comes }) ?? startOn(game, { prey, side: -mine, comes });
}

// a hero who has ducked out of her way since she chose to swoop gets it over his head
function farEnd(game, prey) {
  const { min, max } = swoopRoom(game, AP_SWOOP.draws);

  return { x: max - prey.x > prey.x - min ? max : min };
}

function beside(game, boss, prey, gap) {
  const { min, max } = arenaBounds(game, boss);
  const side = sideOf(boss, prey);
  const there = prey.x + side * gap;
  const x = there > max || there < min ? prey.x - side * gap : there;

  return { x: clamp(x, min, max) };
}

const PLACES = {
  apSwoop: (game, boss, prey) => ({
    ...(swoopStart(game, boss, prey) ?? farEnd(game, prey)),
    height: AP_HEIGHT.swoop,
  }),

  hairLash: (game, boss, prey) => ({
    ...beside(game, boss, prey, AP_LASH.gap + 8),
    height: AP_HEIGHT.open,
    follows: true,
  }),

  apWisps: (game, boss, prey) => ({ ...beside(game, boss, prey, FAR), height: AP_HEIGHT.wisps }),
  stoneFall: (game, boss, prey) => ({ ...beside(game, boss, prey, FAR), height: AP_HEIGHT.stones }),

  falseLights: (game, boss, prey) => ({
    ...beside(game, boss, prey, AP_LIGHTS.wide),
    height: AP_HEIGHT.lights,
  }),
};

// where she glides to before a move, or null for one she makes from wherever she is
export const placeFor = (game, boss, { move, prey }) => PLACES[move]?.(game, boss, prey) ?? null;

// her hair sweeps the court, not the ledges over it, and a swoop needs a way to its prey
export function suits(game, boss, { move, prey }) {
  if (move === 'hairLash') {
    return !isOnLedge(game, prey);
  }

  return move !== 'apSwoop' || swoopStart(game, boss, prey) !== null;
}
