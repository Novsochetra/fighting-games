import { Howl, Howler } from '../../../vendor/howler/howler.js';
import { createReel, isStill, stopReel, unloadReel } from './reel.js';

// Howler's own volumes stop at 1, and the songs are cut with room to spare
const LEVEL = 1.6;

export const createTape = () => ({
  bus: null,
  reels: [],
  playing: null,
  next: null,
  due: 0,
  answers: null,
});

// Howler plays inside the game's own audio context, so the volumes, the pause and the tone of the
// score hold for it too; it only runs where that context does, so it need not wake or rest one
function joinHowler({ context }) {
  const bus = context.createGain();
  bus.gain.value = LEVEL;
  Object.assign(Howler, {
    ctx: context,
    masterGain: bus,
    state: 'running',
    autoUnlock: false,
    autoSuspend: false,
    // what it swaps a stopped song for, or a phone keeps the song in memory; it makes one only as it
    // unlocks a context itself
    _scratchBuffer: context.createBuffer(1, 1, 22050),
  });

  return bus;
}

function loadAnswers(tape, { file, level, clips }) {
  if (tape.answers?.file !== file) {
    tape.answers = { file, level, howl: new Howl({ src: [file], sprite: clips }) };
  }
}

// holds these songs and lets the others go once they are still: a song is some forty megabytes
// decoded, more than a phone gives a page for a whole road of them
export function holdReels(audio, sources) {
  const { tape } = audio.score;
  if (sources.length) {
    tape.bus ??= joinHowler(audio);
    loadAnswers(tape, sources[0].answers);
  }

  const isDone = (reel) => !sources.includes(reel.source) && isStill(reel);
  tape.reels.filter(isDone).forEach(unloadReel);
  const kept = tape.reels.filter((reel) => !isDone(reel));
  const missing = sources.filter((source) => !kept.some((reel) => reel.source === source));
  tape.reels = [...kept, ...missing.map(createReel)];
}

export const plugTape = ({ bus }, desk) => bus?.connect(desk.bus);

export const unplugTape = ({ bus }) => bus?.disconnect();

export function stopTape(tape) {
  if (tape.playing) {
    stopReel(tape.playing);
  }

  Object.assign(tape, { playing: null, next: null });
}

export function playAnswer({ answers }, { clip, level }) {
  if (answers?.howl.state() === 'loaded') {
    answers.howl.volume(level * answers.level, answers.howl.play(clip));
  }
}
