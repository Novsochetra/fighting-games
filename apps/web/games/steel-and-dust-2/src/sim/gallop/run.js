import { GALLOP_PACE as PACE } from '../../data/gallop-run.js';
import { standingEnemies } from '../stage/zones.js';

// `way` is how far they have ridden and `rush` how much of it only the scenery went; `step` is what
// the raft really goes this tick. `marks` keep where along the way each beat's scenery began
export function createRun([first]) {
  return {
    beat: 0,
    held: 0,
    speed: 0,
    step: 0,
    rush: 0,
    way: 0,
    marks: [{ way: 0, field: first.field }],
  };
}

// a raft never waits on open water for a wave that has not come after this long
const NO_WAVE = 240;

function waveBeaten(game, gallop, { wave, clear }) {
  const { stage, arena } = game;
  if (!arena || stage.zoneIndex !== gallop.index) {
    return true;
  }

  const beaten = !stage.spawnQueue.length && standingEnemies(game) <= (clear ? 0 : 1);

  return beaten && (stage.waveIndex >= wave || gallop.run.held > NO_WAVE);
}

const isOver = (game, gallop, beat, held) =>
  beat.ticks === undefined ? waveBeaten(game, gallop, beat) : held >= beat.ticks;

function nextBeat({ run, beats }) {
  run.beat += 1;
  run.held = 0;
  run.marks.push({ way: run.way, field: beats[run.beat].field });
}

// the last way glides in to the mooring, on the speed it has
function paceTo({ speed }, beat, gap) {
  const wanted = beat.pace ?? PACE.full;
  if (beat.to === Infinity) {
    return Math.min(speed + PACE.gain, wanted, Math.sqrt(2 * PACE.glide * gap) + PACE.creep, gap);
  }

  return speed < wanted ? Math.min(wanted, speed + PACE.gain) : Math.max(wanted, speed - PACE.gain);
}

const COMING = new Set(['away', 'far', 'near', 'coming', 'rearing', 'waiting']);

// he only draws the raft once he stands before it, and never leaves a hero on the bank
export const isDrawn = ({ horse }, raft) => raft.sailing && !COMING.has(horse.mode);

function sailOn(game, gallop, raft) {
  const { run, beats, lake } = gallop;
  const beat = beats[run.beat];
  const gap = Math.max(0, Math.min(lake.from + beat.to, raft.mooring) - raft.x);
  run.speed = paceTo(run, beat, gap);
  run.step = Math.min(run.speed, gap);
  run.rush += run.speed - run.step;
  run.way += run.speed;

  if (gap <= run.step && beat.to !== Infinity) {
    run.held += 1;
    if (isOver(game, gallop, beat, run.held)) {
      nextBeat(gallop);
    }
  }
}

export function updateRun(game, gallop, raft) {
  if (isDrawn(gallop, raft)) {
    sailOn(game, gallop, raft);
  } else {
    gallop.run.step = 0;
  }
}
