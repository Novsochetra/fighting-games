// what floats lifts and sinks a pixel, and all that lies on it with it; no two afloat keep time
export const AFLOAT = 0.7;

export const outOfTime = (raft) => raft * 2.1;

// the same whole pixels for a picture and for the deck painted on it, or feet would part from it
export const bobOf = ({ bob, bobAt = 0 }, tick) => Math.round(bob * Math.sin(tick / 55 + bobAt));
