import { blip, click, crunch, hiss, metal, thump } from './layers.js';

function rumble(live, start) {
  thump(live, { start, from: 62, to: 30, duration: 0.9, volume: 0.3 });
  const burn = { type: 'bandpass', from: 420, to: 180, resonance: 0.8 };
  hiss(live, { start, ...burn, attack: 0.2, duration: 0.8, volume: 0.1 });
}

function roar(live, start) {
  [55, 58.5, 110].forEach((frequency) => {
    blip(live, { start, frequency, duration: 1.3, volume: 0.09, wave: 'sawtooth' });
  });
  const wind = { type: 'bandpass', from: 700, to: 220, resonance: 0.9 };
  hiss(live, { start, ...wind, attack: 0.08, duration: 1.1, volume: 0.12 });
  thump(live, { start, from: 90, to: 34, duration: 1, volume: 0.26 });
}

function lift(live, start) {
  const burn = { type: 'bandpass', from: 240, to: 900, resonance: 1.1 };
  hiss(live, { start, ...burn, attack: 0.2, duration: 0.5, volume: 0.09 });
  metal(live, { start: start + 0.42, frequencies: [174, 262], duration: 0.16, volume: 0.05 });
}

function slam(live, start) {
  thump(live, { start, from: 150, to: 28, duration: 0.8, volume: 0.5 });
  crunch(live, { start, duration: 0.32, volume: 0.28, frequency: 600 });
  const dust = { type: 'lowpass', from: 2400, to: 300, resonance: 0.6 };
  hiss(live, { start: start + 0.05, ...dust, attack: 0.03, duration: 0.7, volume: 0.1 });
  metal(live, { start, frequencies: [87, 139, 208], duration: 0.5, volume: 0.07 });
}

const thud = (live, start) => {
  thump(live, { start, from: 130, to: 40, duration: 0.35, volume: 0.3 });
  crunch(live, { start, duration: 0.16, volume: 0.16, frequency: 800 });
};

function scrape(live, start) {
  const grate = { type: 'bandpass', from: 2600, to: 1700, resonance: 3.4 };
  hiss(live, { start, ...grate, attack: 0.02, duration: 0.24, volume: 0.09 });
  crunch(live, { start, duration: 0.2, volume: 0.1, frequency: 1500 });
}

function rush(live, start) {
  const wind = { type: 'bandpass', from: 380, to: 1500, resonance: 1 };
  hiss(live, { start, ...wind, attack: 0.12, duration: 0.6, volume: 0.15 });
  thump(live, { start, from: 80, to: 44, duration: 0.7, volume: 0.24 });
}

function clap(live, start) {
  slam(live, start);
  click(live, { start, volume: 0.24, frequency: 1200 });
  metal(live, { start, frequencies: [196, 311], duration: 0.7, volume: 0.06 });
}

function breath(live, start) {
  const pull = { type: 'bandpass', from: 240, to: 1300, resonance: 1.6 };
  hiss(live, { start, ...pull, attack: 0.9, duration: 2, volume: 0.16 });
  blip(live, { start, frequency: 65, duration: 2.6, volume: 0.07, wave: 'sawtooth' });
}

function bite(live, start) {
  crunch(live, { start, duration: 0.22, volume: 0.34, frequency: 420 });
  thump(live, { start, from: 180, to: 36, duration: 0.5, volume: 0.42 });
  click(live, { start, volume: 0.2, frequency: 1800 });
}

const puff = (live, start) => {
  const fill = { type: 'bandpass', from: 300, to: 900, resonance: 1.4 };
  hiss(live, { start, ...fill, attack: 0.4, duration: 0.2, volume: 0.09 });
};

function spit(live, start) {
  thump(live, { start, from: 240, to: 70, duration: 0.2, volume: 0.26 });
  const blow = { type: 'bandpass', from: 1300, to: 420, resonance: 1.2 };
  hiss(live, { start, ...blow, attack: 0.01, duration: 0.24, volume: 0.12 });
}

function ring(live, start) {
  metal(live, { start, frequencies: [233, 349, 587], duration: 1.4, volume: 0.08 });
  blip(live, { start, frequency: 116, duration: 1.1, volume: 0.06, wave: 'triangle' });
}

function gong(live, start) {
  thump(live, { start, from: 120, to: 60, duration: 0.5, volume: 0.32 });
  metal(live, { start, frequencies: [98, 147, 233, 349, 523], duration: 3, volume: 0.17 });
  metal(live, { start: start + 0.06, frequencies: [101, 239], duration: 2.6, volume: 0.09 });
}

const dull = (live, start) => {
  metal(live, { start, frequencies: [147, 220], duration: 0.22, volume: 0.08 });
  thump(live, { start, from: 140, to: 80, duration: 0.12, volume: 0.14 });
};

const glint = (live, start) => {
  [1175, 1568, 2349].forEach((frequency, i) => {
    blip(live, { start: start + i * 0.07, frequency, duration: 0.5, volume: 0.035, wave: 'sine' });
  });
};

function sun(live, start) {
  [294, 370, 440, 587, 740, 880].forEach((frequency, i) => {
    const later = start + i * 0.12;
    blip(live, { start: later, frequency, duration: 1.8, volume: 0.05, wave: 'triangle' });
  });
}

const stone = (live, start) => {
  crunch(live, { start, duration: 0.24, volume: 0.2, frequency: 520 });
  thump(live, { start, from: 110, to: 44, duration: 0.4, volume: 0.28 });
};

function wake(live, start) {
  blip(live, { start, frequency: 73, duration: 0.9, volume: 0.09, wave: 'sawtooth' });
  [220, 330, 495, 990].forEach((frequency, i) => {
    blip(live, {
      start: start + i * 0.09,
      frequency,
      duration: 0.6,
      volume: 0.035,
      wave: 'triangle',
    });
  });
}

function pop(live, start) {
  thump(live, { start, from: 170, to: 42, duration: 0.3, volume: 0.24 });
  const fire = { type: 'lowpass', from: 3200, to: 400, resonance: 0.6 };
  hiss(live, { start, ...fire, attack: 0.01, duration: 0.3, volume: 0.13 });
  metal(live, { start: start + 0.03, frequencies: [311, 466], duration: 0.3, volume: 0.04 });
}

function blast(live, start) {
  thump(live, { start, from: 140, to: 22, duration: 1.6, volume: 0.6 });
  crunch(live, { start, duration: 0.5, volume: 0.3, frequency: 420 });
  const fire = { type: 'lowpass', from: 4200, to: 160, resonance: 0.5 };
  hiss(live, { start, ...fire, attack: 0.01, duration: 1.9, volume: 0.24 });
  [0.75, 0.95, 1.3].forEach((later, i) => {
    metal(live, {
      start: start + later,
      frequencies: [130 + i * 41, 247],
      duration: 0.4,
      volume: 0.05,
    });
  });
}

export const HIVE_TITAN_SOUNDS = {
  hiveTitanWake: wake,
  hiveTitanPop: pop,
  hiveTitanBlast: blast,
  hiveTitanRise: rumble,
  hiveTitanRoar: roar,
  hiveTitanLift: lift,
  hiveTitanSlam: slam,
  hiveTitanThud: thud,
  hiveTitanScrape: scrape,
  hiveTitanRush: rush,
  hiveTitanClap: clap,
  hiveTitanBreath: breath,
  hiveTitanBite: bite,
  hiveTitanPuff: puff,
  hiveTitanSpit: spit,
  hiveTitanRing: ring,
  hiveTitanGong: gong,
  hiveTitanDull: dull,
  hiveTitanGlint: glint,
  hiveTitanSun: sun,
  hiveTitanStone: stone,
};
