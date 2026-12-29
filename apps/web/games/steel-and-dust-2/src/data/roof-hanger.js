// the Roof Hanger's numbers that are not a move's frames, in ticks and world pixels
export const HANGER = {
  hurtsBeforeLeaving: 2,
  climb: 5,
  // his feet under the roof on his rope, and where the upside-down strip's feet point is drawn
  hangsBelow: 44,
  hangsDrawn: 48,
  // the least room between a floor and the roof over it for him to hang there
  headroom: 56,
  deckDepth: 8,
  // where he comes down again, from the hero, and how far that is from where he went up
  spots: [-88, -56, 56, 88],
  apart: 32,
  edgeMargin: 20,
  // the dust and the bat come this long before he lets go
  tellBeforeDrop: 30,
  flip: { vx: 2.4, vy: -4.2, reach: 64 },
};
