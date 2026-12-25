import { Quaternion, Vector3 } from '../vendor/three/three.module.min.js';

const TURN = 0.0042;
const RIGHT = new Vector3(1, 0, 0);

// in flight a drag steers the ship; in a photo the ship holds still and only the camera goes round
export function turnShipView(sail, { x, y }) {
  const aside = new Quaternion().setFromAxisAngle(sail.up, -x * TURN);
  const tip = new Quaternion().setFromAxisAngle(RIGHT, y * TURN);

  sail.look.premultiply(aside).multiply(tip).normalize();
}
