import { Matrix4, Quaternion, Vector3 } from '../vendor/three/three.module.min.js';

const BEHIND = new Vector3(0, 0.17, -1).normalize();

export const chasePlace = (ship, { look, away }) =>
  ship.clone().addScaledVector(BEHIND.clone().applyQuaternion(look), away);

export function chaseTurn(camera, ship, { look, away }) {
  const aim = ship.clone().addScaledVector(new Vector3(0, -0.02, 0.5).applyQuaternion(look), away);
  const up = new Vector3(0, 1, 0).applyQuaternion(look);

  return new Quaternion().setFromRotationMatrix(new Matrix4().lookAt(camera, aim, up));
}
