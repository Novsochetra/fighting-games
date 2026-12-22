export function noiseBuffer(context, seconds) {
  const length = Math.floor(context.sampleRate * seconds);
  const buffer = context.createBuffer(1, length, context.sampleRate);
  const samples = buffer.getChannelData(0);

  for (let i = 0; i < length; i++) {
    samples[i] = Math.random() * 2 - 1;
  }

  return buffer;
}
