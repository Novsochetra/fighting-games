import { numbered } from './beng-mealea-frames.js';

// what the raft does to the water, counted from its deck's left end: the lap along its canes and its
// honey on the water always, its bow's foam and its wake while it is hauled
const onRaft = (name, x, y, rest = {}) => ({
  frames: numbered(`crossing-raft-${name}`, 3),
  period: 7,
  aboard: true,
  x,
  y,
  ...rest,
});

// a zone's air ends where its road does: the raft lies across the end of the causeway's as it casts
// off, so both zones play this, each its own side of that line
export const RAFT_AIR = {
  kind: 'loops',
  plane: 'front',
  loops: [
    onRaft('under', 72, 206, { period: 12 }),
    onRaft('wake', -62, 195, { underWay: true }),
    onRaft('lap', 72, 203, { period: 9 }),
    onRaft('bow', 128, 200, { underWay: true, period: 6 }),
    {
      aboard: true,
      frames: ['halo-lamp-small'],
      x: 57,
      y: 134,
      alpha: 0.45,
      blend: 'lighter',
    },
  ],
};

export const RAFT_FX = RAFT_AIR.loops.flatMap(({ frames }) => frames);
