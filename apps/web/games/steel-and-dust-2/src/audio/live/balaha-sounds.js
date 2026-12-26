import { blip, click, hiss, thump } from './layers.js';

// the landing's bronze gong: a soft stroke, and its partials ringing on a little out of tune
function gong(live, start) {
  thump(live, { start, from: 190, to: 98, duration: 0.3, volume: 0.2 });
  [98, 147.5, 233, 311, 402].forEach((frequency, i) => {
    const at = start + i * 0.012;
    const [duration, volume] = [3.2 - i * 0.45, 0.13 / (i + 1)];
    blip(live, { start: at, frequency, duration, volume, wave: 'sine' });
  });
}

function hoof(live, start) {
  thump(live, { start, from: 210, to: 120, duration: 0.06, volume: 0.07 });
  const spray = { type: 'bandpass', from: 2600, to: 1500, resonance: 1.1 };
  hiss(live, { start: start + 0.01, ...spray, attack: 0.01, duration: 0.1, volume: 0.022 });
}

function whinny(live, start) {
  const notes = [780, 1040, 930, 1000, 860, 900, 740, 760, 600, 520];
  notes.forEach((frequency, i) => {
    const at = start + i * 0.062;
    const volume = 0.05 * (1 - i / 14);
    blip(live, { start: at, frequency, duration: 0.1, volume, wave: 'sawtooth' });
    blip(live, { start: at, frequency: frequency / 2, duration: 0.1, volume, wave: 'triangle' });
  });
}

function bells(live, start) {
  [2093, 2637, 3136].forEach((frequency, i) => {
    const at = start + i * 0.09;
    blip(live, { start: at, frequency, duration: 0.7, volume: 0.03, wave: 'sine' });
    click(live, { start: at, volume: 0.02, frequency: 5200 });
  });
}

// Balaha, who comes to the gong on the Neak Pean road
export const BALAHA_SOUNDS = { gong, hoof, whinny, bells };
