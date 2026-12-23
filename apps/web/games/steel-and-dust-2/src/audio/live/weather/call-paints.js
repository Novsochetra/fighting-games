import { randomBetween } from '../../../lib/math.js';
import { finish } from '../../synth/finish.js';
import { excitation, modes } from '../../synth/struck.js';
import { createTrack } from '../../synth/track.js';
import { struck } from './bell-tone.js';
import { voice } from './creatures.js';

const RATE = 22050;
const BELL = 587.3;

function bats(track) {
  for (let at = 0; at < 0.9; at += randomBetween(0.035, 0.12)) {
    const from = randomBetween(6200, 8200);
    voice(track, { at, from, to: from * 0.62, seconds: 0.028, level: randomBetween(0.3, 1) });
  }
}

// wet rope and old boards: they stick and slip, quicker and quicker, then hold
function creak(track) {
  const boards = [
    [310, 0.05, 1],
    [720, 0.035, 0.7],
    [1380, 0.02, 0.4],
  ];
  const knock = excitation({ milliseconds: 2, lowpass: 3000, click: 1 }, RATE);
  for (let at = 0, gap = 0.05; at < 0.8; at += gap, gap *= 0.955) {
    modes(track, knock, boards, at);
  }
}

function bell(track) {
  const partials = [
    [0.5, 4.4, 0.5],
    [1, 3.6, 1],
    [1.004, 3.2, 0.5],
    [1.19, 2.2, 0.3],
    [2, 1.4, 0.3],
    [2.74, 0.8, 0.18],
  ];
  struck(track, { frequency: BELL, partials, attack: 0.004 });
}

const CALL_PAINTS = {
  bats: { paint: bats, seconds: 1 },
  creak: { paint: creak, seconds: 0.95 },
  bell: { paint: bell, seconds: 4.4 },
};

export const CALL_NAMES = Object.keys(CALL_PAINTS);

export function bakeCall(context, name) {
  const { paint, seconds } = CALL_PAINTS[name];
  const track = createTrack(Math.round(seconds * RATE), RATE);
  paint(track);
  finish(track);

  const buffer = context.createBuffer(1, track.samples.length, RATE);
  buffer.getChannelData(0).set(track.samples);

  return buffer;
}
