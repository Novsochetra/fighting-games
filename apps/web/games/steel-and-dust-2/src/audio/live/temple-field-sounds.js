import { blip, click, crunch, hiss, thump } from './layers.js';

// a body in a thicket of dry canes: they snap one after another, thorns scratching past
function thornPrick(live, start) {
  [0, 0.018, 0.045, 0.07, 0.11].forEach((at, i) => {
    click(live, { start: start + at, volume: 0.13 - i * 0.018, frequency: 2300 + (i % 3) * 800 });
  });
  const scratch = { type: 'highpass', from: 3600, to: 5200, resonance: 0.9 };
  hiss(live, { start, ...scratch, attack: 0.005, duration: 0.13, volume: 0.06 });
  thump(live, { start, from: 210, to: 110, duration: 0.09, volume: 0.12 });
}

// the foot of a vaulter's pole set down on stone: one hollow bamboo knock, and the pole bending
function polePlant(live, start) {
  blip(live, { start, frequency: 440, duration: 0.07, volume: 0.13 });
  thump(live, { start, from: 260, to: 150, duration: 0.08, volume: 0.16 });
  const bend = { type: 'bandpass', from: 500, to: 1100, resonance: 5 };
  hiss(live, { start: start + 0.05, ...bend, attack: 0.05, duration: 0.14, volume: 0.05 });
}

// old boards crashing down on the stones under them: two flat slaps, a splintering, the last of them
// rocking still
function boardsDown(live, start) {
  thump(live, { start, from: 150, to: 46, duration: 0.35, volume: 0.34 });
  crunch(live, { start, duration: 0.26, volume: 0.2, frequency: 1100 });
  [0.05, 0.13, 0.22, 0.33, 0.41].forEach((at, i) => {
    thump(live, { start: start + at, from: 320 - i * 25, to: 170, duration: 0.05, volume: 0.09 });
  });
}

export const TEMPLE_FIELD_SOUNDS = { thornPrick, polePlant, boardsDown };
