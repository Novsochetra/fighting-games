import { biquad, envelopeGain, oscillator } from './nodes.js';
import { blip, click, hiss, thump } from './layers.js';

// a tone that swells out of nothing and dies away, with no struck edge to it
function swell(live, { start, frequency, to = frequency, attack, decay, volume }) {
  const envelope = envelopeGain(live, {
    destination: live.chain.effectsBus,
    start,
    attack,
    peak: volume,
    decay,
  });
  oscillator(live, {
    wave: 'sine',
    from: frequency,
    to,
    start,
    duration: attack + decay,
    destination: envelope,
  });
}

// her light going on: a breath through glass. Two tones a hair apart that beat against each other, a
// third far over them, and air drawn in and let go; soft, and never a shout
function lureBreath(live, start) {
  swell(live, { start, frequency: 587, to: 622, attack: 0.5, decay: 1.3, volume: 0.026 });
  swell(live, {
    start: start + 0.04,
    frequency: 591,
    to: 618,
    attack: 0.55,
    decay: 1.2,
    volume: 0.022,
  });
  swell(live, {
    start: start + 0.3,
    frequency: 1760,
    to: 1865,
    attack: 0.4,
    decay: 0.9,
    volume: 0.007,
  });

  const drawnIn = { type: 'bandpass', from: 900, to: 2100, resonance: 3 };
  const letGo = { type: 'bandpass', from: 2100, to: 700, resonance: 2.4 };
  hiss(live, { start, ...drawnIn, attack: 0.45, duration: 0.25, volume: 0.014 });
  hiss(live, { start: start + 0.65, ...letGo, attack: 0.2, duration: 0.9, volume: 0.012 });
}

// a flame that shrinks from her: it flaps a few times, lower and lower, and draws a thin breath
function lampGutter(live, start) {
  [0, 0.07, 0.16, 0.23, 0.35].forEach((at, i) => {
    const flap = { type: 'lowpass', from: 900 - i * 110, to: 260, resonance: 0.9 };
    hiss(live, {
      start: start + at,
      ...flap,
      attack: 0.008,
      duration: 0.06,
      volume: 0.04 - i * 0.004,
    });
  });

  const thin = { type: 'bandpass', from: 3200, to: 4200, resonance: 5 };
  hiss(live, { start: start + 0.2, ...thin, attack: 0.15, duration: 0.45, volume: 0.007 });
}

// one flame out: a puff, and the wick's last spit
function lampOut(live, start) {
  const puff = { type: 'lowpass', from: 1300, to: 180, resonance: 0.8 };
  hiss(live, { start, ...puff, attack: 0.012, duration: 0.2, volume: 0.075 });
  thump(live, { start, from: 130, to: 70, duration: 0.1, volume: 0.05 });
  click(live, { start: start + 0.16, volume: 0.025, frequency: 3400 });
}

// the gate's lamp taking light, warm at last: a soft catch, and a low major chord that opens
function lampLit(live, start) {
  const flare = { type: 'lowpass', from: 300, to: 1500, resonance: 0.8 };
  hiss(live, { start, ...flare, attack: 0.06, duration: 0.4, volume: 0.05 });
  [294, 370, 440].forEach((frequency, i) => {
    swell(live, {
      start: start + 0.08 + i * 0.09,
      frequency,
      attack: 0.25,
      decay: 1.4,
      volume: 0.024,
    });
  });
}

// a heavy block hanging at the end of its swing: old rope and a jib taking the weight, a slow groan
// that slides down and the strands ticking under it
function blockCreak(live, start) {
  const envelope = envelopeGain(live, {
    destination: live.chain.effectsBus,
    start,
    attack: 0.05,
    peak: 0.07,
    decay: 0.4,
  });
  const wood = { type: 'bandpass', from: 420, to: 260, resonance: 5, start, duration: 0.45 };
  const body = biquad(live, { ...wood, destination: envelope });
  oscillator(live, {
    wave: 'sawtooth',
    from: 92,
    to: 68,
    start,
    duration: 0.45,
    destination: body,
  });

  [0.03, 0.1, 0.15, 0.27].forEach((at, i) => {
    click(live, { start: start + at, volume: 0.022, frequency: 1300 - i * 140 });
  });
}

// and going through the middle: a great weight of air pushed aside, swelling and gone
function blockWhoosh(live, start) {
  const rush = { type: 'bandpass', from: 220, to: 620, resonance: 1.1 };
  const tail = { type: 'lowpass', from: 700, to: 160, resonance: 0.8 };
  hiss(live, { start, ...rush, attack: 0.13, duration: 0.16, volume: 0.11 });
  hiss(live, { start: start + 0.14, ...tail, attack: 0.03, duration: 0.3, volume: 0.08 });
}

// a foot set down in shallow water: a small slap, the drops off it and the water closing
function wetStep(live, start) {
  const slap = { type: 'bandpass', from: 1500, to: 600, resonance: 1.3 };
  hiss(live, { start, ...slap, attack: 0.004, duration: 0.09, volume: 0.05 });
  thump(live, { start, from: 190, to: 95, duration: 0.06, volume: 0.035 });
  blip(live, { start: start + 0.07, frequency: 940, duration: 0.04, volume: 0.009, wave: 'sine' });
}

function wetLand(live, start) {
  thump(live, { start, from: 150, to: 60, duration: 0.18, volume: 0.13 });
  const spray = { type: 'highpass', from: 1900, to: 800, resonance: 0.8 };
  hiss(live, { start, ...spray, attack: 0.008, duration: 0.32, volume: 0.06 });
  wetStep(live, start + 0.09);
}

export const LURE_SOUNDS = {
  lureBreath,
  lampGutter,
  lampOut,
  lampLit,
  blockCreak,
  blockWhoosh,
  wetStep,
  wetLand,
};
