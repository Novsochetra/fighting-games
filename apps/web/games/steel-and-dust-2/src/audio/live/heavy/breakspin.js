import { click, hiss, thump } from '../layers.js';

const CRACKLES = [
  [0.03, 3400],
  [0.07, 4600],
  [0.12, 2900],
];

// Break Spin turns into a heavy: a shoe scuffs the road, then the air catches fire round his foot
function heavyBreakspinCharge(live, start) {
  const scuff = { type: 'bandpass', from: 2600, to: 1500, resonance: 2.2 };
  hiss(live, { start, ...scuff, attack: 0.004, duration: 0.05, volume: 0.05 });

  const catching = { type: 'bandpass', from: 420, to: 2400, resonance: 1.1 };
  hiss(live, { start: start + 0.04, ...catching, attack: 0.1, duration: 0.06, volume: 0.06 });

  CRACKLES.forEach(([at, frequency]) => {
    click(live, { start: start + at, volume: 0.03, frequency });
  });
}

// the kick let go: a gust of flame over a low whump
function heavyBreakspinRelease(live, start) {
  const gust = { type: 'bandpass', from: 2100, to: 520, resonance: 1 };
  hiss(live, { start, ...gust, attack: 0.005, duration: 0.15, volume: 0.04 });
  thump(live, { start, from: 140, to: 56, duration: 0.11, volume: 0.06 });
}

export const BREAKSPIN_HEAVY_SOUNDS = { heavyBreakspinCharge, heavyBreakspinRelease };
