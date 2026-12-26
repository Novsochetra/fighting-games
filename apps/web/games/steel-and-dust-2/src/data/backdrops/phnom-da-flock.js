const beat = (frame) => `far-bird-${frame}`;

export const FLOCK_FX = [0, 1, 2].map(beat);

export const FLOCK = { kind: 'birds', plane: 'back', frames: [0, 1, 2, 1].map(beat) };
