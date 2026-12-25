const ROOM = 8;
const TAG_HEIGHT = 34;
const HEAD = 4;
const CONTROLS = 172;
const SMALL = 70;
const TAG_LETTER = 12;
const TAG_SIDES = 44;

const reachOf = ({ radius }) => radius + ROOM;

// a frame pointed at has its name above and a picked one below, so the two names never meet
export function tagBox({ place, target, isPicked }) {
  const width = target.name.length * TAG_LETTER + TAG_SIDES;
  const reach = reachOf(place) + ROOM;

  return {
    left: place.x - width / 2,
    top: isPicked ? place.y + reach : place.y - reach - TAG_HEIGHT,
    width,
    height: TAG_HEIGHT,
  };
}

export const liftOver = ({ place, isPicked }) =>
  reachOf(place) + (isPicked ? 0 : TAG_HEIGHT + ROOM);

export const hasRoomForTag = (seen, screen) => {
  const { top, height } = tagBox(seen);

  return top > HEAD && top + height < screen.h - CONTROLS;
};

export function boxesOf(seen) {
  if (!seen.isNamed) {
    return [];
  }

  const { x, y } = seen.place;
  const reach = reachOf(seen.place);
  const frame = { left: x - reach, top: y - reach, width: reach * 2, height: reach * 2 };

  return reach < SMALL ? [tagBox(seen), frame] : [tagBox(seen)];
}

function restartLockOn(frame) {
  frame.getAnimations?.().forEach((motion) => {
    motion.cancel();
    motion.play();
  });
}

function createReticle(box, kind) {
  const document = box.ownerDocument;
  const frame = document.createElement('div');
  const tag = document.createElement('b');
  frame.className = `reticle ${kind}`;
  frame.hidden = true;
  frame.append(tag);
  box.append(frame);

  return (seen) => {
    frame.hidden = !seen;
    if (!seen) {
      frame.dataset.key = '';
      return;
    }

    const { target, place } = seen;
    tag.hidden = !seen.isNamed;
    if (frame.dataset.key !== target.key) {
      frame.dataset.key = target.key;
      tag.textContent = target.name;
      restartLockOn(frame);
    }

    const side = Math.round(reachOf(place) * 2);
    Object.assign(frame.style, {
      width: `${side}px`,
      height: `${side}px`,
      translate: `${place.x - side / 2}px ${place.y - side / 2}px`,
    });
  };
}

export const createReticles = (box) => ({
  showHovered: createReticle(box, 'hovered'),
  showPicked: createReticle(box, 'picked'),
  showAhead: createReticle(box, 'ahead'),
});
