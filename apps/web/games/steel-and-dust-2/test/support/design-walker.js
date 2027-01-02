import { MISSIONS } from '../../src/data/missions/index.js';
import { STEP_UP, floorBelow } from '../../src/sim/stage/terrain.js';
import { hop, routeGame, startAt, step, walkTo } from './route-walker.js';
import { press, release, tap } from './test-game.js';

// how far before a step he jumps, and how far over his feet he looks for a floor: a low way's, or as
// high as he jumps
const LOOK_AHEAD = 14;
export const LOW = 24;
export const HIGH = 50;

// a hero on a zone written in the columns and rows of its design, `left` being the design's first
// column from the zone's left wall
export function onDesign(theme, { scene, left }) {
  const mission = MISSIONS.find((one) => one.theme === theme);
  const index = mission.zones.findIndex((zone) => zone.scene === scene);
  const { game, zone } = routeGame(theme, index);

  return { game, hero: game.player, at: (column) => zone.left + left + column };
}

export function startOnRow(game, x, row) {
  startAt(game, x);
  game.player.y = row ?? game.player.y;
}

// only a player's own inputs: he walks on to x, and jumps where the floor ahead rises or falls by
// more than a step; `rows` are those his feet have been on
export function walkAlong(game, to, reach) {
  const { player: hero } = game;
  const side = to > hero.x ? 1 : -1;
  const direction = side > 0 ? 'right' : 'left';
  const rows = [];

  press(game, direction);
  for (let i = 0; i < 2500 && side * (to - hero.x) > 0; i++) {
    const ahead = floorBelow(game.terrain, hero.x + side * LOOK_AHEAD, hero.y - reach);
    const jump = Math.abs(hero.y - ahead) > STEP_UP && !hero.airborne;
    Object.assign(game.input.pressed, { jump });
    Object.assign(game.input.held, { jump });
    step(game);
    if (!hero.airborne) {
      rows.push(hero.y);
    }
  }

  release(game, direction);

  return {
    passed: side * (hero.x - to) >= 0,
    highest: Math.min(...rows),
    lowest: Math.max(...rows),
  };
}

function leapStraightUp(game, x) {
  walkTo(game, x);
  step(game, 40);

  tap(game, 'jump');
  step(game, 60);
}

// one standing jump after another, each [from, toward] in road x, straight up where the two are one;
// the row he ends on
export function climb(game, jumps) {
  for (const [from, to] of jumps) {
    if (from === to) {
      leapStraightUp(game, from);
    } else {
      hop(game, { from, to });
    }
  }

  return game.player.y;
}
