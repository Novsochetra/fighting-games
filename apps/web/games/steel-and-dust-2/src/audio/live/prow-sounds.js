import { blip, click, crunch, hiss, thump } from './layers.js';

// a heavy plank set down on its end: a hollow knock and a smaller one as it rocks still
function boardKnock(live, start) {
  thump(live, { start, from: 210, to: 92, duration: 0.13, volume: 0.26 });
  blip(live, { start, frequency: 320, duration: 0.07, volume: 0.07, wave: 'triangle' });
  thump(live, { start: start + 0.09, from: 180, to: 96, duration: 0.08, volume: 0.1 });
}

// the same plank falling flat: a wide slap, then the rattle of it coming to rest
function boardClap(live, start) {
  thump(live, { start, from: 160, to: 58, duration: 0.24, volume: 0.32 });
  crunch(live, { start, duration: 0.09, volume: 0.12, frequency: 1200 });
  [0.12, 0.2, 0.26].forEach((at, i) => {
    thump(live, { start: start + at, from: 230, to: 120, duration: 0.06, volume: 0.09 - i * 0.02 });
  });
}

// the warning of a charge: a foot stamped down, then the board hauled back, creaking low
function boardStamp(live, start) {
  thump(live, { start, from: 120, to: 40, duration: 0.2, volume: 0.36 });
  thump(live, { start: start + 0.11, from: 150, to: 62, duration: 0.12, volume: 0.2 });
  blip(live, {
    start: start + 0.14,
    frequency: 98,
    duration: 0.24,
    volume: 0.05,
    wave: 'sawtooth',
  });
}

// the warning of a swing: the paddle going up, a thin creak that climbs
function paddleRaise(live, start) {
  [420, 500, 590, 700].forEach((frequency, i) => {
    blip(live, {
      start: start + i * 0.06,
      frequency,
      duration: 0.07,
      volume: 0.035,
      wave: 'triangle',
    });
  });
  const breath = { type: 'bandpass', from: 500, to: 1500, resonance: 1.2 };
  hiss(live, { start, ...breath, attack: 0.12, duration: 0.2, volume: 0.05 });
}

function boardCrack(live, start) {
  crunch(live, { start, duration: 0.12, volume: 0.2, frequency: 1700 });
  [0, 0.03, 0.08].forEach((at, i) => {
    click(live, { start: start + at, volume: 0.12 - i * 0.03, frequency: 2400 - i * 500 });
  });
}

export const PROW_SOUNDS = { boardKnock, boardClap, boardStamp, paddleRaise, boardCrack };
