// the raiders' craft on Phnom Da's old canal. Boats poled over (`poled`) keep off the banks, where the
// engine boats run on up them, and lie end on to the deck they make for, only their bows over its end
// (`bowOver`); they are drawn a step darker, in the lane beyond the ferry. Each has its wreck, broken
// by blows, and herself going down whole, tipped by the stern (`Down`: `frames` side by side)
const DOWN_FRAMES = 4;

const craft = (kind, name, { wreckTopY, downTopY, ...boat }) => {
  const { width, deckLeft, topY } = boat;

  return {
    [kind]: { file: `${name}.png`, poled: true, bowOver: 4, ...boat },
    [`${kind}Wreck`]: { file: `${name}-wreck.png`, width, deckLeft, topY: wreckTopY ?? topY },
    [`${kind}Down`]: {
      file: `${name}-down.png`,
      frames: DOWN_FRAMES,
      width,
      deckLeft,
      topY: downTopY,
    },
  };
};

export const CANAL_BOATS = {
  ...craft('pdPunt', 'pd-punt-canal', { width: 88, deckLeft: 10, topY: 3, downTopY: 21 }),
  ...craft('pdLongboat', 'pd-longboat-canal', {
    width: 96,
    deckLeft: 17,
    topY: 30,
    downTopY: 25,
    crew: 2,
  }),
  // the longboat with a mat roof over her after half, for one of her men to ride in on
  ...craft('pdSampan', 'pd-sampan-canal', {
    width: 96,
    deckLeft: 17,
    topY: 36,
    downTopY: 33,
    crew: 2,
    roofs: [[8, 48, 32]],
  }),
  // a raft of big bamboos under a low thatched hutch, whose roof is a lower step than the sampan's
  ...craft('pdRaft', 'pd-raft-canal', {
    width: 96,
    deckLeft: 14,
    topY: 30,
    downTopY: 27,
    crew: 2,
    roofs: [[8, 46, 26]],
  }),
  // the raft that follows it, under no more than a low frame with their catch
  ...craft('pdRaftOpen', 'pd-raft-open-canal', {
    width: 96,
    deckLeft: 14,
    topY: 30,
    downTopY: 23,
    crew: 2,
  }),
};
