import { Howl, Howler } from '../../../../../../packages/howler/src/vendor/howler.js';
import { letGoWhenEnded } from './let-go.js';
import { createReel, isStill, stopReel, unloadReel } from './reel.js';

// Howler's own volumes stop at 1, and the songs are cut with room to spare
const LEVEL = 1.6;

export const createTape = () => ({
  bus: null,
  drain: null,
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

  const drain = context.createGain();
  drain.gain.value = 0;
  drain.connect(context.destination);

  Object.assign(Howler, {
    ctx: context,
    masterGain: bus,
    state: 'running',
    autoUnlock: false,
    autoSuspend: false,
  });

  return { bus, drain };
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
    if (!tape.bus) {
      Object.assign(tape, joinHowler(audio));
    }

    loadAnswers(tape, sources[0].answers);
  }

  const isDone = (reel) => !sources.includes(reel.source) && isStill(reel);
  tape.reels.filter(isDone).forEach(unloadReel);
  const kept = tape.reels.filter((reel) => !isDone(reel));
  const missing = sources.filter((source) => !kept.some((reel) => reel.source === source));
  tape.reels = [...kept, ...missing.map(createReel)];
}

function leadTo(bus, destination) {
  bus?.disconnect();
  bus?.connect(destination);
}

export const plugTape = ({ bus }, desk) => leadTo(bus, desk.bus);

// cut off at once, but run on into a silent drain: a song that is taken out of the audio graph
// never ends in Safari, which then keeps it in memory
export const unplugTape = ({ bus, drain }) => leadTo(bus, drain);

export function stopTape(tape) {
  if (tape.playing) {
    stopReel(tape.playing);
  }

  Object.assign(tape, { playing: null, next: null });
}

export function playAnswer({ answers }, { clip, level }) {
  if (answers?.howl.state() === 'loaded') {
    const id = answers.howl.play(clip);
    answers.howl.volume(level * answers.level, id);
    letGoWhenEnded(answers.howl, id);
  }
}
