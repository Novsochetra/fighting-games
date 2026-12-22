import { clamp } from '../lib/scalar.js';

export function createEngineVoice(synth) {
  const { context } = synth;
  const roar = synth.hiss('lowpass', 420);
  const wind = synth.hiss('bandpass', 1300, 0.5);
  const flame = synth.hiss('lowpass', 170, 1.2);
  const whines = [synth.hum('triangle', 610), synth.hum('triangle', 617)];
  const passing = synth.hiss('bandpass', 500, 0.8);

  const ease = (setting, value, seconds = 0.12) =>
    setting.setTargetAtTime(value, context.currentTime, seconds);

  const silence = () =>
    [roar, wind, flame, passing, ...whines].forEach(({ gain }) => ease(gain.gain, 0, 0.3));

  return {
    silence,

    // `inside` is how far the view sits in the cockpit, `beside` how near another jet passes.
    follow: ({ throttle, burner, speed, load }, { inside, beside }) => {
      const hush = 1 - inside * 0.4;
      const strain = clamp((Math.abs(load) - 2) / 5, 0, 1);
      ease(roar.gain.gain, (0.09 + throttle * 0.12) * hush);
      ease(roar.filter.frequency, (260 + throttle * 420 + burner * 300) * hush);
      ease(wind.gain.gain, (clamp((speed - 120) / 260, 0, 1) * 0.07 + strain * 0.05) * hush);
      ease(wind.filter.frequency, 700 + speed * 3.2 + strain * 900);
      ease(flame.gain.gain, burner * 0.5);
      ease(passing.gain.gain, beside * 0.34, 0.06);
      ease(passing.filter.frequency, 320 + beside * 700, 0.06);
      whines.forEach(({ source, gain }, i) => {
        ease(source.frequency, 430 + throttle * 300 + i * 6);
        ease(gain.gain, 0.007 + inside * 0.006);
      });
    },
  };
}
