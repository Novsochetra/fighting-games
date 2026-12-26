import { Quaternion, Vector3 } from '../../vendor/three/three.module.min.js';

const BEHIND_THE_CAMERA = new Vector3(9, -13, 60);
const HALF_TURN = new Quaternion().setFromAxisAngle(new Vector3(0, 1, 0), Math.PI);

function fromShip({ eye, quat, toPlanet, sail }) {
  const from = sail.rel.clone().applyQuaternion(toPlanet);
  const turn = toPlanet.clone().multiply(sail.quat);

  return {
    from,
    turn,
    velocity: new Vector3(0, 0, sail.speed).applyQuaternion(turn),
    first: {
      offset: eye.clone().sub(from),
      quat,
      look: toPlanet.clone().multiply(sail.look),
    },
  };
}

// from the planets no ship is seen yet, so it comes from behind the camera and flies past it
function fromAfar({ eye, quat }) {
  const behind = BEHIND_THE_CAMERA.clone().applyQuaternion(quat);
  const turn = quat.clone().multiply(HALF_TURN);

  return {
    from: eye.clone().add(behind),
    turn,
    velocity: new Vector3(),
    first: { offset: behind.negate(), quat, look: turn },
  };
}

// `eye` is from the planet's middle and, like `turn` and the sail, does not turn with the planet;
// the way down does, or the ground would slide away under the ship
export function wayDown({ eye, turn, toPlanet, sail }) {
  const seen = {
    eye: eye.clone().applyQuaternion(toPlanet),
    quat: turn.clone().premultiply(toPlanet),
  };

  return sail ? fromShip({ ...seen, toPlanet, sail }) : fromAfar(seen);
}
