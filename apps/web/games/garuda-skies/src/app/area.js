const MARGIN = 14;
const THUMB_ROOM = 178;

// Where the cards and dials may stand, in dots: clear of the edges and of a phone's notch. `thumbs`
// is how much of the foot the touch keys cover on a phone held upright.
export function areaOf({ wide, tall, ratio, dot, isPhone, safe }) {
  const toDots = (length) => Math.ceil((length * ratio) / dot);
  const left = MARGIN + toDots(safe.left);
  const top = MARGIN - 2 + toDots(safe.top);
  const right = Math.floor(wide / dot) - MARGIN - toDots(safe.right);
  const bottom = Math.floor(tall / dot) - MARGIN + 2 - toDots(safe.bottom);
  const isUpright = isPhone && tall > wide;

  return {
    left,
    top,
    right,
    bottom,
    width: right - left,
    height: bottom - top,
    middle: Math.round((left + right) / 2),
    isPhone,
    isUpright,
    thumbs: isUpright ? toDots(THUMB_ROOM + safe.bottom) : 0,
  };
}
