import { starState } from '../../sim/galaxy.js';
import { canFlyTo } from './actions.js';
import { placeOf, thingsInView } from './targets.js';

const FAR_COUNTS = 4;
const HOLD_ON = 36;
const FORMING_COUNTS = 160;

const isOnScreen = ({ x, y }, { w: width, h: height }) => x > 0 && x < width && y > 0 && y < height;

const isForming = (ui, { kind, thing }) =>
  kind === 'star' && starState(thing, ui.g.T + ui.off) === 'forming';

export const isCovered = ({ x, y }, discs) =>
  discs.some(([left, top, radius]) => Math.hypot(left - x, top - y) < radius);

// two stars side by side would swap the frame at every sway of the ship, so it holds on to one
function distanceFrom(middle, { target, place }, before) {
  const { x, y, radius, haze } = place;
  const gap = Math.max(0, Math.hypot(x - middle.x, y - middle.y) - radius);

  return gap + haze * FAR_COUNTS - (target.key === before?.key ? HOLD_ON : 0);
}

function nearestToTheMiddle(ui, before) {
  const { size } = ui.g;
  const middle = { x: size.w / 2, y: size.h / 2 };

  return thingsInView(ui)
    .filter((target) => canFlyTo(ui, target))
    .map((target) => ({ target, place: placeOf(ui, target) }))
    .filter(({ place }) => place && isOnScreen(place, size))
    .filter(({ target, place }) => target.kind !== 'star' || !isCovered(place, ui.discs ?? []))
    .map((seen) => ({
      ...seen,
      distance:
        distanceFrom(middle, seen, before) + (isForming(ui, seen.target) ? FORMING_COUNTS : 0),
    }))
    .sort((one, other) => one.distance - other.distance)[0]?.target;
}

export function aheadOf(ui, before = null) {
  const { isOpen, target: picked } = ui.inspector;

  if (isOpen && picked && canFlyTo(ui, picked)) {
    return picked;
  }

  return nearestToTheMiddle(ui, before) ?? null;
}
