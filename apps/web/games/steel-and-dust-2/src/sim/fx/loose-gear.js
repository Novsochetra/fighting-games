import { GEAR_LIES, GEAR_PIECES } from '../../data/gear-pieces.js';
import { waterRowUnder } from '../hazards/bridge-planks.js';
import { floorBelow } from '../stage/terrain.js';
import { addSplash } from '../summons/splashes.js';
import { keepBeside } from './beside-bearer.js';
import { addDust } from './particles.js';

export function dropGear(game, { bearer, direction, pieces }) {
  return pieces.map((piece) => {
    const { rise, slide, ahead } = GEAR_PIECES[piece];
    const gear = {
      kind: 'gear',
      piece,
      sprite: bearer.def.sprite,
      hits: bearer.boardHits ?? 0,
      facing: bearer.facing,
      x: bearer.x + bearer.facing * ahead,
      y: bearer.y,
      from: bearer.y,
      floor: bearer.y,
      vx: direction * slide,
      vy: -rise,
      frame: 0,
      turn: 0,
      held: 0,
      time: 0,
      duration: GEAR_LIES,
    };
    game.effects.push(gear);

    return gear;
  });
}

function turnOver(gear, steps) {
  if (++gear.held > steps[gear.turn][1] && gear.turn < steps.length - 1) {
    gear.turn++;
    gear.held = 1;
  }

  return steps[gear.turn];
}

// what lies under it by now: its bearer may have been in the air, or it flies out over a lake, where
// wood floats
function findFloor({ terrain }, gear) {
  const ground = floorBelow(terrain, gear.x, gear.from);
  const water = waterRowUnder(terrain, gear.x) ?? Infinity;
  Object.assign(gear, { floor: Math.min(ground, water), floats: water < ground });
}

function strikeWater(game, { x, floor, floats }) {
  if (floats) {
    addSplash(game, { x, y: floor });
    game.io.sfx('splash', false, { x });
  }

  return floats;
}

function strikeGround(game, gear, { dust, sound, flat, lays }) {
  const { x, floor } = gear;
  const turn = flat.includes(gear.frame) ? lays : 0;
  Object.assign(gear, { landed: true, turn, held: 0, vy: 0, hangs: 0, y: floor });
  if (!strikeWater(game, gear)) {
    addDust(game, { x, y: floor, count: dust });
    game.io.sfx(sound, false, { x });
  }
}

function settle(gear, { settle: steps }) {
  const [frame, , lift] = turnOver(gear, steps);
  const still = gear.turn === steps.length - 1;

  gear.x += still ? 0 : gear.vx * 0.4;
  Object.assign(gear, { frame, y: gear.floor - lift - gear.hangs });
}

// the raft it lies on may sink: it drops after it, as it lies, into the lake. A deck that only goes by
// behind it does not lift it
function dropAfter(game, gear, { weight }) {
  const lay = gear.floor;
  findFloor(game, gear);
  gear.floor = gear.floats ? gear.floor : Math.max(lay, gear.floor);
  gear.hangs += Math.max(0, gear.floor - lay);
  if (gear.hangs === 0) {
    return;
  }

  gear.vy += weight;
  gear.hangs = Math.max(0, gear.hangs - gear.vy);
  if (gear.hangs === 0) {
    gear.vy = 0;
    strikeWater(game, gear);
  }
}

export function stepGear(game, gear) {
  const piece = GEAR_PIECES[gear.piece];
  if (gear.by) {
    keepBeside(gear, piece);
  }

  if (gear.landed) {
    dropAfter(game, gear, piece);
    settle(gear, piece);

    return;
  }

  gear.vy += gear.weight ?? piece.weight;
  gear.x += gear.vx;
  gear.y += gear.vy;
  [gear.frame] = turnOver(gear, piece.spin);
  findFloor(game, gear);

  // down when its lowest corner is, as it is turned by now
  if (gear.vy > 0 && gear.y >= gear.floor + piece.hub - piece.lows[gear.frame]) {
    strikeGround(game, gear, piece);
    settle(gear, piece);
  }
}
