import { missionAt } from '../../../data/missions/index.js';
import { stepSeconds } from '../conductor.js';
import { isDue } from '../is-due.js';
import { isReady, startReel, steerReel, stopReel } from './reel.js';
import { holdReels } from './tape.js';

const BAR = 16;

const LAST_PARTS = ['boss', 'peace'];

// the song of the loot waits until the boss is met: with the court's and the last road's still held,
// it would be a fourth
function partsNear({ missionIndex, stage }, section) {
  if (LAST_PARTS.includes(section)) {
    return LAST_PARTS;
  }

  const { zones } = missionAt(missionIndex);
  const [zone, next] = zones.slice(stage?.zoneIndex ?? 0);

  return [zone.scene, next?.scene ?? 'boss'];
}

// their songs are held from the title on, with the one still played, so each is there before it is
// wanted
export function keepTapes(audio, { game, score }) {
  const { section } = audio.score.conductor;
  const parts = [section, ...partsNear(game, section)].filter(Boolean);
  holdReels(audio, [...new Set(parts.map((part) => score[part]))]);
}

// the first song starts as soon as it can; the next one waits for a bar, and the one before plays on
// for as long as it is not there yet
function changeTo(audio, { reel, section }) {
  const { tape, conductor } = audio.score;
  const beat = stepSeconds(section);
  if (tape.next !== reel) {
    Object.assign(tape, { next: reel, due: conductor.since });
  }

  if (tape.playing && !isDue(audio.context, tape.due)) {
    return;
  }

  if (!isReady(reel)) {
    tape.due += tape.playing ? BAR * beat : 0;

    return;
  }

  if (tape.playing) {
    stopReel(tape.playing);
  }

  startReel(reel, conductor.heat);
  Object.assign(tape, { playing: reel, next: null });
  // the beat is counted from here
  Object.assign(conductor, { step: 1, next: audio.context.currentTime + beat });
}

export function runTape(audio, section) {
  const { tape, conductor } = audio.score;
  const reel = tape.reels.find(({ source }) => source === section);
  if (reel && tape.playing !== reel) {
    changeTo(audio, { reel, section });
  }

  if (tape.playing) {
    steerReel(tape.playing, conductor.heat);
  }
}
