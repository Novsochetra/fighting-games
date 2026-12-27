// how far a raider is drawn [behind his feet's spot, before it], in world px, by his sheet; raider-reach.test.js holds
// each number to the sheets

// as he lies
export const LYING_REACH = {
  vineman: [25, 14],
  hauler: [27, 18],
  raider: [17, 18],
  cutter: [18, 18],
  slinger: [21, 13],
  bomber: [17, 17],
  bulwark: [24, 19],
  sentry: [19, 15],
  scorpion: [21, 21],
  roller: [19, 15],
};
export const USUAL_REACH = [18, 18];

// as he stands: his feet
export const STANDING_REACH = {
  vineman: [9, 6],
  hauler: [11, 10],
  raider: [9, 10],
  cutter: [9, 10],
  slinger: [9, 10],
  bomber: [8, 8],
  bulwark: [12, 13],
  sentry: [10, 10],
  scorpion: [15, 17],
  roller: [9, 10],
};
