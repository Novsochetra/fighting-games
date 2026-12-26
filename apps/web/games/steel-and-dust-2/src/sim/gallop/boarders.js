import { BOARD, CROUCH, RIDING, STROKES, SWAY } from '../../data/gallop-boarding.js';
import { BALAHA } from '../../data/gallop-run.js';
import { GRAVITY } from '../fighters/physics.js';
import { spawnRaiderAt } from '../stage/spawn-enemy.js';
import { keepThatch, leapAboard } from './leaps-aboard.js';
import { addPrint } from './prints.js';
import { flyOver, sendVaulter } from './vault.js';
import { waitingPose } from './waits.js';

const STEADY = new Set(['idle', 'walk']);
const LEAPING = new Set(['idle', 'walk', 'air']);
// ticks between one of a crew's strokes and the next's, so no two row together
const PHASE = 17;

const crouchOf = (kind) => CROUCH[kind] ?? CROUCH.others;

// set down in the air, to take the landing in his knees as one who leaps aboard does
export function spawnOntoDeck(game, kind, { x, y, vy }) {
  const raider = spawnRaiderAt(game, kind, { x, y });
  Object.assign(raider, { airborne: true, state: 'air', vy, vx: 0, boards: { leapt: true } });

  return raider;
}

function ridingPose(kind, time) {
  const waiting = waitingPose(kind, time);
  if (waiting) {
    return waiting;
  }

  const [strip, frames, ticks] = RIDING[kind] ?? RIDING.others;

  return [strip, frames[Math.floor(time / ticks) % frames.length]];
}

function dipBlade(gallop, { kind, x, facing, posed }, [, frame]) {
  const stroke = STROKES[kind];
  if (stroke?.frame === frame && posed?.[1] !== frame) {
    addPrint(gallop, { kind: 'ring', x: x + stroke.ahead * (facing ?? 1), y: BALAHA.waterY });
  }
}

// he drives the raft or holds on, swaying with it, and does nothing else (`posed`); while he `rides`
// he is drawn with his raft, behind all that stands on the heroes' own
function ride(game, raider, i) {
  const time = game.tickCount + i * PHASE;
  const sways = Math.round(SWAY.by * Math.sin(time * SWAY.rate));
  const pose = ridingPose(raider.kind, time);
  dipBlade(game.gallop, raider, pose);
  Object.assign(raider, { rides: true, posed: pose, sways });
}

function letGo(raider) {
  Object.assign(raider, { rides: false, posed: null, sways: 0, boards: null });
}

function leap(game, raft, raider) {
  letGo(raider);
  Object.assign(raider, { airborne: true, state: 'air', ...leapAboard(raft, raider) });
  raider.boards = { leapt: true };
  game.io.sfx('jump', false, { x: raider.x });
}

function comeAboard(game, raft, { raider, i }) {
  raider.boards ??= { time: 0, waits: BOARD.waits + i * BOARD.apart };
  const { boards } = raider;
  boards.time += 1;
  if (boards.time <= boards.waits) {
    ride(game, raider, i);
  } else if (boards.time <= boards.waits + BOARD.crouches) {
    Object.assign(raider, { rides: true, posed: crouchOf(raider.kind) });
  } else {
    leap(game, raft, raider);
  }
}

// his own raft lies half behind the heroes' deck: as he comes down he is let through its planks, or
// he would land on what he leapt from
function passDecks(game, raft, raider) {
  for (const { y, raiders } of game.boats) {
    if (raiders && raider.vy > 0 && raider.y < y && raider.y + raider.vy + GRAVITY >= y) {
      raider.y = Math.min(y + 0.5, raft.y - 1);
    }
  }
}

function comeDown(game, raft, raider) {
  if (raider.airborne) {
    passDecks(game, raft, raider);
    flyOver(raider);

    return;
  }

  const { boards } = raider;
  boards.lands = (boards.lands ?? 0) + 1;
  raider.posed = crouchOf(raider.kind);
  if (boards.lands > BOARD.lands) {
    letGo(raider);
    keepThatch(raft, raider);
  }
}

function crewOf(boat, raft) {
  const middle = raft.x + raft.width / 2;

  return [...boat.raiders].sort(
    (first, second) => Math.abs(first.x - middle) - Math.abs(second.x - middle),
  );
}

// whoever is struck on the way is let go at once, and falls as anybody does
export function updateBoarders(game, raft) {
  for (const boat of game.boats.filter(({ raiders }) => raiders)) {
    if (boat.state === 'racing') {
      sendVaulter(game, raft, boat);
    }

    crewOf(boat, raft).forEach((raider, i) => {
      if (raider.boards?.leapt) {
        return;
      }

      if (raider.rides && !STEADY.has(raider.state)) {
        letGo(raider);
      } else if (boat.state === 'racing') {
        ride(game, raider, i);
      } else if (boat.state === 'docked' && raider.rides) {
        comeAboard(game, raft, { raider, i });
      }
    });
  }

  for (const raider of game.fighters.filter(({ boards }) => boards?.leapt)) {
    if (LEAPING.has(raider.state)) {
      comeDown(game, raft, raider);
    } else {
      letGo(raider);
    }
  }
}
