import { BOAT_KINDS, breakOf, downOf, emptyOf, wreckOf } from '../../data/boats.js';
import { ridesBoat } from '../../sim/hazards/boat-motion.js';
import { pictureFrame, wayFled } from './boat-frames.js';

// one that `breaks` shows its back broken first, till it is so far down
const sunkAs = ({ kind, sink = 0 }) =>
  sink < BOAT_KINDS[kind].breaks ? breakOf(kind) : wreckOf(kind);

const DRAWN_AS = {
  sinking: sunkAs,
  tipped: ({ kind }) => wreckOf(kind),
  foundering: ({ kind }) => downOf(kind),
};

export const goesDown = ({ state }) => state === 'sinking' || state === 'foundering';

const isManned = (boat) =>
  boat.raiders?.some((raider) => raider.aboard === boat || ridesBoat(boat, raider));

export function kindDrawn(boat) {
  const { kind, state, wreck } = boat;
  if (DRAWN_AS[state]) {
    return wreck ?? DRAWN_AS[state](boat);
  }

  return BOAT_KINDS[kind].inside && !isManned(boat) ? emptyOf(kind) : kind;
}

// what `flees` a wreck runs on ahead of it, or, with a bank there (`fleesBack`), turned round and back
function runOf({ flees }, { boat, tick }) {
  const fled = flees ? wayFled(flees, { boat, tick }) : 0;
  const back = Boolean(flees && boat.fleesBack);

  return { ahead: back ? -fled : fled, back };
}

// one that tips as she goes down has `frames` side by side, from level to the last seen of her
function frameOf(picture, { boat, kind, tick }) {
  const { frames, frameWidth } = picture;
  if (frames) {
    return { frame: Math.min(frames - 1, Math.floor((boat.tilt ?? 0) * frames)) };
  }

  const isCut = Boolean(frameWidth) || kind.density !== undefined;

  return isCut ? { frame: pictureFrame(picture, { boat, gait: kind.gait, tick }) } : {};
}

// a picture's measures on the road: a beast's is measured in its own pixels (`density` of them to one of the
// world's), one only painted `finer` than the road in the road's
function sizeOf(image, picture, { density = 1, finer }) {
  const grain = finer ?? density;
  const width = picture.frameWidth ?? image.width / (picture.frames ?? 1);

  return { width: width / grain, height: image.height / grain };
}

// where the sprite lies, and which frame of its strip: a raiders' boat in from the right is turned round,
// its deck with it, but for a `cart`, whose team leads the same way whichever side it comes from, and one
// come up from `astern`, whose prow is ahead
export function placeOf(image, { boat, picture, kind, tick }) {
  const { density = 1, finer, cart, astern } = kind;
  const { width, height } = sizeOf(image, picture, kind);
  const mirrored = boat.side > 0 && !cart && !astern;
  const deckLeft = picture.deckLeft / density;
  const { ahead, back } = runOf(picture, { boat, tick });
  const x = Math.round((boat.x + ahead) * density) / density;
  const sunk = Math.round(boat.sink ?? 0) + (boat.bob ?? 0);

  return {
    x: x - (mirrored ? width - deckLeft - kind.width : deckLeft),
    y: boat.y - picture.topY / density + sunk,
    turned: mirrored || back,
    width,
    height,
    ...(finer && { size: [width, height] }),
    ...frameOf(picture, { boat, kind, tick }),
  };
}

// of two carts at one end of a deck the outer is drawn first, or its ox would run across the wheel of
// the one ahead of it
const cartsOut = ({ kind, berth = 0 }) => (BOAT_KINDS[kind].cart ? berth : 0);
const outerCartFirst = (first, second) => cartsOut(second) - cartsOut(first);

// a cart in chase goes nearer to the eye than the beast it follows, or its ox would walk with his face in the
// beast's rump; what it leaves lying lies further off again
const isInChase = (boat) => BOAT_KINDS[boat.kind].cart && boat.side < 0 && !DRAWN_AS[boat.state];

export const inFarLane = (boat) => Boolean(boat.raiders) && !isInChase(boat);

// the raiders' boats come alongside on the far side of the convoy, so they are drawn behind it
export const farSideFirst = (boats) => [
  ...boats.filter(inFarLane).sort(outerCartFirst),
  ...boats.filter((boat) => !boat.raiders),
  ...boats.filter((boat) => boat.raiders && !inFarLane(boat)).sort(outerCartFirst),
];
