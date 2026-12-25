import { Vector3 } from '../vendor/three/three.module.min.js';
import { clamp } from '../sim/core.js';
import { helmOf } from './helm.js';

const TURN = 1.25;
const PACE = 0.55;
const BOOST = 2.6;
const EASE = 2.4;
const STILL = 0.002;

function point({ chart, sail: { fwd, up } }, { turn, nose }, dt) {
  const aside = turn * dt * TURN;
  const raised = nose * dt * TURN;

  fwd.applyAxisAngle(up, -aside);
  const side = new Vector3().crossVectors(up, fwd).normalize();
  fwd.applyAxisAngle(side, -raised).normalize();
  up.applyAxisAngle(side, -raised).addScaledVector(fwd, -up.dot(fwd)).normalize();

  chart.turn(aside, -raised);
}

// from far off, a ship at one fixed speed would look as if it stood still
export function createMapFlight(game) {
  const way = new Vector3();
  let pace = 0;

  const ease = ({ gas, isBoosted }, dt) => {
    const wanted = gas * PACE * (isBoosted ? BOOST : 1) * game.opt.shipSpeed;
    pace += (wanted - pace) * clamp(dt * EASE);

    if (!gas && Math.abs(pace) < STILL) {
      pace = 0;
    }
  };

  return {
    get pace() {
      return pace;
    },

    begin(speed) {
      pace = clamp(speed / game.chart.scale, -PACE * BOOST, PACE * BOOST);
    },

    fly(dt) {
      const { chart, sail, voyage } = game;
      const helm = helmOf(game);

      point(game, helm, dt);
      if (helm.gas && !chart.isFollowing) {
        game.takeHelm();
      }

      ease(helm, dt);
      if (pace) {
        voyage.drift(way.copy(sail.fwd).multiplyScalar(pace * chart.scale * dt));
      }

      sail.speed = pace * chart.scale;
      if (chart.isFollowing) {
        chart.follow(voyage.at, voyage.farAt());
      }
    },
  };
}
