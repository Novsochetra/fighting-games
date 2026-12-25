import { Matrix4, Quaternion, Vector3 } from '../vendor/three/three.module.min.js';
import { clamp } from '../sim/core.js';

const TURN = 0.0042;
const STEEPEST = 1.4;
const CHASE_PACE = 7;
const CATCH_UP = 6;
const LEVEL_PACE = 2;
const SECONDS_LEFT_ALONE = 1.5;

const aheadOf = (quat) => new Vector3(0, 0, 1).applyQuaternion(quat);

function lookingAlong(ahead, up) {
  const aside = new Vector3().crossVectors(up, ahead).normalize();
  const above = new Vector3().crossVectors(ahead, aside);

  return new Quaternion().setFromRotationMatrix(new Matrix4().makeBasis(aside, above, ahead));
}

function turned({ look, up }, { x, y }) {
  const ahead = aheadOf(look);
  const steepness = Math.asin(clamp(ahead.dot(up), -1, 1));
  const wanted = clamp(steepness - y * TURN, -STEEPEST, STEEPEST);
  const flat = ahead.addScaledVector(up, -Math.sin(steepness)).normalize();
  flat.applyAxisAngle(up, -x * TURN).multiplyScalar(Math.cos(wanted));

  return lookingAlong(flat.addScaledVector(up, Math.sin(wanted)), up);
}

// The camera chases the ship until the player looks round it. Then it keeps its own direction, so
// a ship that turns to what the player looks at ends up ahead of them, and steering by hand calls
// the camera back behind the ship.
export function createShipView(sail) {
  let isHeld = false;
  let leftAlone = 0;
  let pace = CHASE_PACE;

  const hold = () => {
    isHeld = true;
    leftAlone = 0;
    pace = 0;
  };

  const chase = (aim, dt) => {
    pace = Math.min(CHASE_PACE, pace + CATCH_UP * dt);
    sail.look.slerp(aim, clamp(dt * pace));
  };

  return {
    hold,

    reset() {
      isHeld = false;
      pace = CHASE_PACE;
    },

    follow({ look, aim, isSteering, dt }) {
      leftAlone += dt;
      if (look.x || look.y) {
        hold();
        sail.look.copy(turned(sail, look));
      }

      if (isSteering && leftAlone > SECONDS_LEFT_ALONE) {
        isHeld = false;
      }

      if (isHeld) {
        sail.look.slerp(turned(sail, { x: 0, y: 0 }), clamp(dt * LEVEL_PACE));
      } else {
        chase(aim, dt);
      }
    },
  };
}
