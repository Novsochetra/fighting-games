const burst = (type, from, upto, shape) => ({ make: 'burst', type, from, upto, ...shape });
const tone = (type, from, upto, shape) => ({ make: 'tone', type, from, upto, ...shape });

const note = (pitch, delay, volume = 0.1) =>
  tone('square', pitch, pitch, { seconds: 0.11, volume, delay, rise: 0.004 });

export const SOUNDS = {
  move: [tone('square', 620, 640, { seconds: 0.035, volume: 0.05, rise: 0.003 })],
  step: [tone('square', 760, 820, { seconds: 0.04, volume: 0.06, rise: 0.003 })],
  confirm: [
    burst('highpass', 2600, 1500, { seconds: 0.04, volume: 0.1 }),
    note(523, 0),
    note(784, 0.07),
  ],
  back: [note(523, 0, 0.08), note(349, 0.06, 0.08)],
  locked: [tone('sawtooth', 120, 90, { seconds: 0.16, volume: 0.13 })],
  ready: [note(523, 0, 0.07), note(659, 0.05, 0.07), note(988, 0.1, 0.09)],
  countdown: [tone('square', 440, 440, { seconds: 0.12, volume: 0.09 })],
  go: [tone('square', 880, 880, { seconds: 0.42, volume: 0.11 })],
  stamp: [
    tone('sine', 150, 60, { seconds: 0.12, volume: 0.4 }),
    burst('lowpass', 1200, 200, { seconds: 0.08, volume: 0.2 }),
  ],

  view: [
    burst('bandpass', 900, 2600, { seconds: 0.16, volume: 0.16, rise: 0.05 }),
    tone('square', 980, 1240, { seconds: 0.05, volume: 0.05 }),
  ],
  roll: [burst('bandpass', 380, 1700, { seconds: 0.85, volume: 0.42, rise: 0.36 })],
  burner: [
    tone('sine', 92, 38, { seconds: 0.5, volume: 0.6 }),
    burst('lowpass', 900, 180, { seconds: 0.7, volume: 0.5, rise: 0.03 }),
  ],
  launch: [
    tone('sine', 130, 45, { seconds: 0.2, volume: 0.42 }),
    burst('bandpass', 2400, 320, { seconds: 1.7, volume: 0.5, delay: 0.18, rise: 0.08 }),
  ],
  empty: [
    tone('square', 240, 200, { seconds: 0.05, volume: 0.08 }),
    burst('highpass', 2600, 1500, { seconds: 0.05, volume: 0.1 }),
  ],
  gun: [
    burst('bandpass', 1500, 500, { seconds: 0.07, volume: 0.3, rise: 0.003 }),
    tone('square', 170, 90, { seconds: 0.05, volume: 0.1, rise: 0.003 }),
  ],
  hit: [tone('square', 1480, 1100, { seconds: 0.05, volume: 0.09, rise: 0.003 })],
  hurt: [
    burst('bandpass', 700, 240, { seconds: 0.16, volume: 0.5, rise: 0.004 }),
    tone('sawtooth', 190, 80, { seconds: 0.12, volume: 0.16 }),
  ],
  lockOn: [
    tone('square', 1320, 1320, { seconds: 0.07, volume: 0.06 }),
    tone('square', 1760, 1760, { seconds: 0.12, volume: 0.07, delay: 0.08 }),
  ],
  warning: [tone('square', 1040, 760, { seconds: 0.13, volume: 0.09 })],
  dodged: [
    burst('bandpass', 2600, 420, { seconds: 0.7, volume: 0.4, rise: 0.1 }),
    note(988, 0.1, 0.06),
    note(1318, 0.17, 0.06),
  ],
  victory: [note(523, 0), note(659, 0.09), note(784, 0.18), note(1046, 0.27, 0.12)],
  downed: [
    tone('sawtooth', 420, 70, { seconds: 1.1, volume: 0.2 }),
    burst('lowpass', 2000, 90, { seconds: 1.8, volume: 0.8 }),
  ],
  blast: [
    tone('sine', 95, 24, { seconds: 1.5, volume: 0.95 }),
    burst('lowpass', 2600, 70, { seconds: 2.8, volume: 0.95 }),
  ],
};
