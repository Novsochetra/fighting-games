import { breath, glass } from './glass.js';
import { blip, click, thump } from './layers.js';

// her ribbon torn on the thorns: glass cracking, and canes
function apSnag(live, start) {
  glass(live, { start, from: 1568, to: 622, swell: 0.003, duration: 0.7, volume: 0.07 });
  glass(live, {
    start: start + 0.04,
    from: 1109,
    to: 415,
    swell: 0.003,
    duration: 0.6,
    volume: 0.05,
  });
  for (let i = 0; i < 8; i++) {
    click(live, { start: start + i * 0.035, volume: 0.09, frequency: 2400 + (i % 3) * 700 });
  }
}

function apFree(live, start) {
  breath(live, { start, from: 600, to: 2800, swell: 0.1, duration: 0.3, volume: 0.09 });
  glass(live, { start, from: 440, to: 880, swell: 0.08, duration: 0.3, volume: 0.04 });
}

// half her health gone: the court goes cold
function apTurns(live, start) {
  glass(live, { start, from: 220, to: 208, swell: 0.6, duration: 1.4, volume: 0.07 });
  glass(live, { start, from: 233, to: 220, swell: 0.8, duration: 1.2, volume: 0.05 });
  breath(live, { start, from: 300, to: 700, swell: 0.9, duration: 1.1, volume: 0.07 });
}

// five lights where there was one
function apLights(live, start) {
  [587, 698, 880, 1047, 1175].forEach((from, i) => {
    glass(live, { start: start + i * 0.14, from, swell: 0.08, duration: 0.9, volume: 0.035 });
  });
  breath(live, { start, from: 400, to: 1600, swell: 0.6, duration: 0.8, volume: 0.06 });
}

function apFound(live, start) {
  glass(live, { start, from: 1397, to: 349, swell: 0.004, duration: 0.9, volume: 0.07 });
  thump(live, { start, from: 170, to: 70, duration: 0.24, volume: 0.16 });
}

// struck, she never cries out: a glass touched too hard
function apHurt(live, start) {
  glass(live, { start, from: 932, to: 740, swell: 0.004, duration: 0.26, volume: 0.04 });
}

// beaten: everything goes quiet round one long note
function apGoes(live, start) {
  glass(live, { start, from: 440, to: 392, swell: 0.05, duration: 2, volume: 0.06 });
  breath(live, { start, from: 1400, to: 300, swell: 0.2, duration: 1.4, volume: 0.05 });
}

// the cold note finds its way to a warm chord
function apTurnsWarm(live, start) {
  [262, 330, 392].forEach((from, i) => {
    glass(live, { start: start + i * 0.12, from, swell: 0.4, duration: 1.6, volume: 0.04 });
  });
}

function apLamp(live, start) {
  [523, 659, 784].forEach((frequency, i) => {
    blip(live, { start: start + i * 0.07, frequency, duration: 0.7, volume: 0.04, wave: 'sine' });
  });
}

export const AP_MOODS = {
  apSnag,
  apFree,
  apTurns,
  apLights,
  apFound,
  apHurt,
  apGoes,
  apTurnsWarm,
  apLamp,
};
