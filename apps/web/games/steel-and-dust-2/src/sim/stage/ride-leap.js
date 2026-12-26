// how a raider leaps from a ledge to a ride's deck: gathered at the sill, up, tucked, reaching for the
// planks, and the landing taken in his knees; its pictures are a sheet of their own
const GATHER = 8;
const LANDING = 9;
const STANDS_UP = 4;
const FRAMES = { gathers: [1, 0], slides: 3, flies: [2, 3, 4], squats: 5, straightens: 6 };
// the shares of the way over at which he tucks his legs up and lets them down again
const TUCKS = 0.3;
const REACHES = 0.62;

const setFrame = (raider, frame) => {
  raider.leap = { strip: `${raider.kind}Leap`, frame };
};

// the ticks before he leaps in which he is up to something: gathering himself on the ledge, or coming
// down the rope from over the screen
const SLIDE = 28;
const SLIDES_FROM = 130;
export const leadOf = (from) => (from === 'above' ? SLIDE : GATHER);

export function getReady({ raider, start, from, wait }) {
  if (wait > leadOf(from)) {
    return;
  }

  if (from === 'above') {
    raider.y = Math.round(start.y - SLIDES_FROM * (wait / SLIDE) ** 1.5);
    setFrame(raider, FRAMES.slides);
  } else {
    setFrame(raider, FRAMES.gathers[wait > GATHER / 2 ? 1 : 0]);
  }
}

// one still waiting for his turn is seen once he is on the rope
export const isOnRope = ({ from, wait, leaps }) => leaps && from === 'above' && wait < SLIDE;

export function fly(raider, share) {
  setFrame(raider, FRAMES.flies[(share >= TUCKS ? 1 : 0) + (share >= REACHES ? 1 : 0)]);
}

// held where he lands for as long as his knees take it, open to a blow
export function touchDown(raider) {
  raider.hitstop = LANDING;
  raider.leap = { strip: `${raider.kind}Leap`, landed: true };
}

export function leapFrame({ leap, state, hitstop }) {
  if (!leap?.landed) {
    return leap ? [leap.strip, leap.frame] : null;
  }

  if (state !== 'idle' || !hitstop) {
    return null;
  }

  return [leap.strip, hitstop > STANDS_UP ? FRAMES.squats : FRAMES.straightens];
}
