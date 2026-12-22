import { SCALE, TUNES } from '../data/tunes.js';

const AHEAD_SECONDS = 0.25;

const pitchOf = (tune, digit, octave) => {
  const step = Number(digit);
  const half = SCALE[step % SCALE.length] + 12 * Math.floor(step / SCALE.length);

  return tune.root * octave * 2 ** (half / 12);
};

const hiss = (type, from, shape) => ({ make: 'burst', type, from, upto: from * 0.7, ...shape });
const skin = (from, upto, shape) => ({ make: 'tone', from, upto, ...shape });

const DRUMS = {
  k: skin(130, 42, { seconds: 0.16, volume: 0.5 }),
  t: skin(96, 70, { seconds: 0.3, volume: 0.3 }),
  s: hiss('bandpass', 1900, { seconds: 0.12, volume: 0.16 }),
  h: hiss('highpass', 7000, { seconds: 0.04, volume: 0.06 }),
};

function playStep(synth, tune, { step, delay }) {
  const beat = 30 / tune.tempo;
  const at = (line) => (line[step] === '-' ? null : line[step]);

  if (at(tune.roneat)) {
    const from = pitchOf(tune, at(tune.roneat), 1);
    synth.tone({ type: 'triangle', from, seconds: beat * 2.2, volume: 0.17, delay, rise: 0.004 });
    synth.tone({ from: from * 2.01, seconds: beat, volume: 0.05, delay, rise: 0.003 });
  }

  if (at(tune.under)) {
    const from = pitchOf(tune, at(tune.under), 0.5);
    synth.tone({ type: 'square', from, seconds: beat * 1.1, volume: 0.024, delay });
  }

  if (at(tune.bass)) {
    const from = pitchOf(tune, at(tune.bass), 0.25);
    synth.tone({ type: 'sawtooth', from, seconds: beat * 1.4, volume: 0.05, delay });
  }

  if (at(tune.drums)) {
    const { make, ...voice } = DRUMS[at(tune.drums)];
    synth[make]({ ...voice, delay });
  }
}

// Writes the next few notes ahead of time, so a slow frame never makes the tune stumble.
export function createMusic(synth) {
  const player = { name: null, step: 0, next: 0 };

  return {
    play: (name) => {
      if (player.name !== name) {
        Object.assign(player, { name, step: 0, next: synth.context.currentTime + 0.12 });
      }
    },

    update: () => {
      const tune = TUNES[player.name];
      if (!tune) {
        return;
      }

      const now = synth.context.currentTime;
      player.next = Math.max(player.next, now - 0.05);
      while (player.next < now + AHEAD_SECONDS) {
        playStep(synth, tune, { step: player.step, delay: Math.max(0, player.next - now) });
        player.step = (player.step + 1) % (tune.bars * 8);
        player.next += 30 / tune.tempo;
      }
    },
  };
}
