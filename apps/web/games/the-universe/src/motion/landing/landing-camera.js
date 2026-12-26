import { Matrix4, Quaternion, Vector3 } from '../../vendor/three/three.module.min.js';
import { clamp, lerp, smooth } from '../../sim/core.js';
import { chasePlace, chaseTurn } from '../ship-chase.js';

const AWAY = 34;
const JOIN_SECONDS = 1.4;
const LOOK_PACE = 3.4;
const EASE_IN_SECONDS = 1;
const OVER_THE_TREES = 0.3;
const LEAST_GAP = 2.5;
const FULL_TURN = Math.PI * 2;

const chaseView = { look: new Quaternion(), away: AWAY };
const chaseOffset = chasePlace(new Vector3(), chaseView);
const BEHIND_SHIP = {
  offset: chaseOffset,
  turn: chaseTurn(chaseOffset, new Vector3(), chaseView),
};

const shortWay = (from, to) =>
  from + ((((to - from + Math.PI) % FULL_TURN) + FULL_TURN) % FULL_TURN) - Math.PI;

function polar(offset, level) {
  const { x, y, z } = offset.clone().applyQuaternion(level.clone().invert());

  return {
    away: Math.hypot(x, y, z),
    aside: Math.atan2(x, z),
    above: Math.atan2(y, Math.hypot(x, z)),
  };
}

function fromPolar({ away, aside, above }, level) {
  const flat = Math.cos(above) * away;

  return new Vector3(
    Math.sin(aside) * flat,
    Math.sin(above) * away,
    Math.cos(aside) * flat,
  ).applyQuaternion(level);
}

// a straight way from behind the ship to the astronaut could cut through the hull, so the camera
// goes round it, a little higher on the way to see over the trees
function swung(from, to, { level, share }) {
  const [start, end] = [polar(from, level), polar(to, level)];

  return fromPolar(
    {
      away: lerp(start.away, end.away, share),
      aside: lerp(start.aside, shortWay(start.aside, end.aside), share),
      above: lerp(start.above, end.above, share) + OVER_THE_TREES * Math.sin(Math.PI * share),
    },
    level,
  );
}

const lookingAt = (from, to, up) =>
  new Quaternion().setFromRotationMatrix(new Matrix4().lookAt(from, to, up));

// `first` is where the camera is as the landing begins, `last` where it follows the astronaut from
export function createLandingCamera({ first, last, pad, ground }) {
  const look = first.look.clone();
  const level = pad.quat;
  const lastOffset = last.pos.clone().sub(pad.at);

  const back = look.clone().invert();
  const firstView = {
    offset: first.offset.clone().applyQuaternion(back),
    turn: back.clone().multiply(first.quat),
  };

  // joined in the frame of the look, so a ship that turns round takes the camera with it
  const chase = (joined) => ({
    offset: firstView.offset.clone().lerp(BEHIND_SHIP.offset, joined).applyQuaternion(look),
    turn: look.clone().multiply(firstView.turn.clone().slerp(BEHIND_SHIP.turn, joined)),
  });

  return {
    follow({ ship, wanted, time, swing, dt }) {
      look.slerp(wanted, clamp(dt * LOOK_PACE * smooth(0, EASE_IN_SECONDS, time)));

      const { offset, turn } = chase(smooth(0, JOIN_SECONDS, time));
      const share = smooth(0, 1, swing);
      const pos = ship
        .clone()
        .add(share > 0 ? swung(offset, lastOffset, { level, share }) : offset);
      const lowest = ground(pos.clone().normalize()) + LEAST_GAP;
      if (swing < 1 && pos.length() < lowest) {
        pos.setLength(lowest);
      }

      const watching = lookingAt(pos, ship, pos.clone().normalize());
      turn.slerp(watching, smooth(0, 0.4, share)).slerp(last.quat, smooth(0.45, 1, share));

      return { pos, quat: turn };
    },
  };
}
