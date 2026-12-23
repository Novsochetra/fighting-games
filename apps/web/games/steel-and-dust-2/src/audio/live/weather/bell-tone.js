const TURN = Math.PI * 2;

// one steady sine, dying away over `seconds`; made by turning a point round a circle, which costs a
// phone a fraction of a sine worked out for every sample
function partial({ samples, sampleRate }, { frequency, seconds, level, attack = 0.002 }) {
  const turn = (TURN * frequency) / sampleRate;
  const fade = Math.exp(-6.9 / (seconds * sampleRate));
  const carry = 2 * fade * Math.cos(turn);
  const damp = fade * fade;
  const rise = Math.max(1, attack * sampleRate);
  const count = Math.min(samples.length, Math.ceil(seconds * sampleRate));
  let last = 0;
  let next = Math.sin(turn) * level;

  for (let i = 0; i < count; i++) {
    samples[i] += last * Math.min(1, i / rise);
    const after = carry * next - damp * last;
    last = next;
    next = after;
  }
}

export function struck(track, { frequency, partials, attack }) {
  for (const [ratio, seconds, level] of partials) {
    partial(track, { frequency: frequency * ratio, seconds, level, attack });
  }
}
