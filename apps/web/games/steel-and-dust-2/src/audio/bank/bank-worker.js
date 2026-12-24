import { synthesizeTake } from './synthesize.js';

self.onmessage = ({ data: { orders, sampleRate } }) => {
  for (const { key, pitches } of orders) {
    const takes = pitches.map((pitch, take) => synthesizeTake(key, { pitch, take, sampleRate }));
    self.postMessage(
      { key, takes },
      takes.map(({ buffer }) => buffer),
    );
  }
};
