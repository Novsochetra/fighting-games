import { blip, click, crunch, hiss, metal, thump } from './layers.js';
import { biquad, envelopeGain, noise, oscillator } from './nodes.js';

// the note a bull calls on, [seconds in, Hz]: up to it, held as it wavers, and let fall
const CALL = [
  [0, 240],
  [0.16, 500],
  [0.26, 545],
  [0.38, 515],
  [0.5, 548],
  [0.62, 512],
  [0.74, 530],
  [1.25, 215],
];
const CALL_SECONDS = 1.3;

// the pitch, or a filter's, run along the call
function sing(param, start, times) {
  param.setValueAtTime(CALL[0][1] * times, start);
  for (const [at, frequency] of CALL.slice(1)) {
    param.linearRampToValueAtTime(frequency * times, start + at);
  }
}

// a bull elephant trumpeting: reeds a little apart, breath among them, through the horn of the trunk
function trumpet(live, start) {
  const duration = CALL_SECONDS;
  const held = { attack: 0.08, hold: 0.62, decay: 0.6 };
  const destination = envelopeGain(live, {
    ...{ destination: live.chain.effectsBus, start, peak: 0.075 },
    ...held,
  });
  const horn = { type: 'bandpass', from: 700, resonance: 0.9 };
  const open = biquad(live, { ...horn, start, duration, destination });
  sing(open.frequency, start, 2.7);

  for (const apart of [1, 1.012, 1.5]) {
    const reed = { wave: 'sawtooth', from: CALL[0][1], start, duration, destination: open };
    sing(oscillator(live, reed).frequency, start, apart);
  }

  noise(live, { start, duration, destination: open, rate: 0.6 }).loop = true;
  thump(live, { start, from: 90, to: 60, duration: 0.7, volume: 0.05 });
}

// a layer longer than the noise it is made of, so the noise goes round
function blow(live, { type, from, to, resonance, start, attack, hold, decay, volume }) {
  const destination = envelopeGain(live, {
    ...{ destination: live.chain.effectsBus, start, peak: volume },
    ...{ attack, hold, decay },
  });
  const duration = attack + hold + decay;
  const filter = { type, from, to, resonance, start, duration, destination };
  noise(live, { start, duration, destination: biquad(live, filter) }).loop = true;
}

const BRONZE = [784, 1662, 2461, 3530];

// a small bronze bell at a bull's neck or on a landing's post: two swings of the tongue
function bell(live, start) {
  [0, 0.31].forEach((at, i) => {
    const volume = 0.07 - i * 0.025;
    metal(live, { start: start + at, frequencies: BRONZE, duration: 1.1, volume });
    click(live, { start: start + at, volume: volume * 0.5, frequency: 2600 });
  });
}

// one beat of great wings: the air taken hold of, then let go
function wingBeat(live, start) {
  const gather = { type: 'bandpass', from: 260, to: 620, resonance: 1.1 };
  const push = { type: 'bandpass', from: 900, to: 170, resonance: 0.9 };

  hiss(live, { start, ...gather, attack: 0.1, duration: 0.12, volume: 0.14 });
  hiss(live, { start: start + 0.12, ...push, attack: 0.03, duration: 0.4, volume: 0.34 });
  thump(live, { start: start + 0.13, from: 105, to: 42, duration: 0.3, volume: 0.26 });
}

const AXLE = { frequency: 372, duration: 0.17, volume: 0.055, wave: 'sawtooth' };

// an ox-cart coming on: wooden wheels over dry ground, a dry axle complaining once a turn
function oxCart(live, start) {
  const wheels = { type: 'lowpass', from: 210, to: 150, resonance: 0.9 };

  blow(live, { ...wheels, start, attack: 0.25, hold: 0.5, decay: 0.6, volume: 0.3 });
  [0.02, 0.19, 0.31, 0.52, 0.68, 0.83, 1.02].forEach((at, i) => {
    const volume = 0.13 - (i % 3) * 0.035;
    thump(live, { start: start + at, from: 130 + (i % 2) * 40, to: 62, duration: 0.09, volume });
    click(live, { start: start + at, volume: 0.025, frequency: 1500 });
  });
  for (const at of [0.12, 0.74]) {
    blip(live, { start: start + at, ...AXLE });
    blip(live, { start: start + at + 0.13, ...AXLE, frequency: 428 });
  }
}

// something heavy coming down in deep dust: a soft blow, the puff, and the grains falling back
function dustBurst(live, start) {
  const puff = { type: 'lowpass', from: 1700, to: 320, resonance: 0.7 };
  const grains = { type: 'bandpass', from: 4600, to: 3000, resonance: 1 };

  thump(live, { start, from: 120, to: 46, duration: 0.22, volume: 0.26 });
  hiss(live, { start, ...puff, attack: 0.012, duration: 0.45, volume: 0.2 });
  crunch(live, { start, duration: 0.12, volume: 0.08, frequency: 700 });
  hiss(live, { start: start + 0.12, ...grains, attack: 0.08, duration: 0.5, volume: 0.03 });
}

// a gust seen coming over open ground: it swells for the second of its warning, leans on whoever
// stands there, and lets go, sand hissing along in it
function sandGust(live, start) {
  const coming = { type: 'bandpass', from: 220, to: 640, resonance: 1.6 };
  const leaning = { type: 'bandpass', from: 640, to: 300, resonance: 1.3 };
  const sand = { type: 'highpass', from: 5200, to: 3400, resonance: 0.8 };

  blow(live, { ...coming, start, attack: 1.15, hold: 0.1, decay: 1.6, volume: 0.24 });
  blow(live, { ...leaning, start: start + 0.9, attack: 0.4, hold: 1.4, decay: 1.4, volume: 0.24 });
  blow(live, { ...sand, start: start + 0.4, attack: 0.9, hold: 1.2, decay: 1.2, volume: 0.03 });
}

// Preah Khan's dry road: the elephant and its bell, the carts, the wind, and Krut's wings
export const DUST_SOUNDS = { trumpet, bell, wingBeat, oxCart, dustBurst, sandGust };
