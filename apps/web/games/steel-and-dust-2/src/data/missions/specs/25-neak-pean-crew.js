// how the raiders of this road fight, where other roads leave them as they were (`crew` on the
// mission)
export const RIVER_CREW = {
  // one with a hero this far under him and this near beside him comes down after so many ticks, off a
  // ledge or a tread too high to strike from, or after `hemmed` where he has no room to back off; one
  // who throws stands further off, where he could only look on (`inRange`)
  comesDown: { below: 12, beside: 60, inRange: 130, after: 90, hemmed: 20 },
  // how near two of them may stand to each other, and to one who holds a board out before him
  apart: 24,
  boardApart: 30,
  // a turn to strike: only for one this near to the hero and level with him, how likely he takes it, a
  // tick, and how long he may hold it for nothing. Who throws needs none: he throws first after so many
  // ticks, and then again after as many as `throwsEvery`
  turns: { near: 96, takes: 0.1, holds: 90, throwsFirst: 70, throwsEvery: 150 },
  // the others wait in a line on each side of the hero (within `reach`): how far off the first stands,
  // and the room of each behind him; the side comes on and draws back by `step` in turns of `every`
  // ticks, each man `after` ticks after the one before him
  line: { reach: 190, first: 64, apart: 27, boardApart: 32, step: 20, every: 64, after: 8 },
  // with the whole crew on one side of him, a light one leaps over the hero: from between how near and
  // how far, how far behind him he lands, and how long until the next may
  flanks: { least: 23, from: 84, lands: 46, every: 110 },
  // the tallest face they leap up, where others stand under anything over 48
  climbs: 60,
  // no pale line behind what a raider swings, stabs or throws
  plainBlows: true,
  // how long a diver swept off his feet stays under, and how long after one diver leaves the water or
  // the ground the next may
  divesAgain: 90,
  divesApart: 16,
  // the poler curls until he is all but down: opened high up he would stand in the air
  timelines: { poleVault: { frameAt: [0, 5, 12, 15, 19, 27, 40, 44, 54, 66] } },
  // how long the last of a wave may stand behind his board before he swings
  lastWaits: 36,
  // how far off the screen a hero who runs on may leave one still walking in
  keepsUp: 30,
  // what is said of a guard the first time it stops the hero, where the kind has more to say than any
  // shield does
  hints: { oarsman: 'oar' },
};
