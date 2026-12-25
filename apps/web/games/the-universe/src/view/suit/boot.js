import { GRAPHITE, NAVY, RUBBER } from '../../art/model-colors.js';
import { HIP } from './joints.js';
import { board, box, moved, plate } from '../sculpt/plates.js';
import { along, around } from '../sculpt/seams.js';
import { band, patch, strapProfile, wrap } from '../sculpt/shapes.js';
import { limbSkin } from '../sculpt/skins.js';
import { between, loop } from '../sculpt/vectors.js';

const ring = (side) => (y, wide, front, back) => ({
  y,
  x: side * (HIP[0] + 0.004),
  wide,
  front,
  back,
  square: 2.6,
});

const upperRings = (side) => {
  const at = ring(side);

  return [
    at(0.05, 0.1, 0.242, 0.13),
    at(0.09, 0.1, 0.24, 0.13),
    at(0.125, 0.096, 0.222, 0.126),
    at(0.155, 0.09, 0.178, 0.12),
    at(0.182, 0.086, 0.128, 0.114),
    at(0.215, 0.084, 0.1, 0.106),
    at(0.27, 0.086, 0.094, 0.1),
  ];
};

function sculptSole(clay, side) {
  const at = ring(side);
  const skin = limbSkin([
    at(0, 0.098, 0.232, 0.128),
    at(0.012, 0.11, 0.252, 0.142),
    at(0.055, 0.112, 0.258, 0.145),
    at(0.068, 0.106, 0.25, 0.138),
  ]);

  clay.paint('paint', RUBBER);
  wrap(clay, skin, { from: 0, to: 0.068, steps: 6, sides: 26 });
  clay.paint('paint', NAVY);

  for (const turn of [-0.41, -0.3, -0.19, -0.075, 0.075, 0.19, 0.3, 0.41]) {
    const tread = [
      [-0.028, 0.004],
      [0.028, 0.004],
      [0.022, 0.044],
      [-0.022, 0.044],
    ];
    patch(
      clay,
      skin,
      tread.map(([across, height]) => [turn + across, height]),
      { rise: 0.007, bevel: 0.004, rings: 1, pieces: 2 },
    );
  }

  clay.paint('stripe');
  band(clay, around(skin, 0.062, 26), strapProfile(0.014, 0.004), { isClosed: true });
}

function sculptGrip(clay, side) {
  const under = board({
    at: [side * (HIP[0] + 0.004), 0.004, 0.05],
    facing: [0, -1, 0],
    up: [0, 0, 1],
  });
  const shape = Array.from({ length: 20 }, (_, i) => {
    const angle = (i / 20) * Math.PI * 2;

    return [Math.cos(angle) * 0.1, Math.sin(angle) * 0.184];
  });

  clay.paint('paint', RUBBER);
  plate(clay, under, shape, { depth: 0.002, bevel: 0.004 });
  clay.paint('paint', GRAPHITE);

  for (const [place, width] of [
    [0.125, 0.1],
    [0.075, 0.14],
    [0.025, 0.15],
    [-0.075, 0.14],
    [-0.125, 0.11],
  ]) {
    plate(clay, under, moved(box(width, 0.026, 0.006), 0, place), { depth: 0.01, bevel: 0.004 });
  }
}

function sculptUpper(clay, side) {
  const skin = limbSkin(upperRings(side));

  clay.paint('paint', NAVY);
  wrap(clay, skin, { from: 0.052, to: 0.269, steps: 11, sides: 24 });

  clay.paint('cloth');
  const toe = [
    [-0.13, 0.072],
    [0, 0.072],
    [0.13, 0.072],
    [0.12, 0.112],
    [0.085, 0.142],
    [0, 0.156],
    [-0.085, 0.142],
    [-0.12, 0.112],
  ];
  patch(clay, skin, loop(toe, 24), { rise: 0.011, bevel: 0.007, rings: 4, pieces: 1 });

  const heel = [
    [0.41, 0.076],
    [0.59, 0.076],
    [0.58, 0.125],
    [0.42, 0.125],
  ];
  patch(clay, skin, heel, { rise: 0.01, bevel: 0.006, rings: 2 });

  const strap = (height, turns) =>
    along(
      skin,
      between(-turns, turns, 14).map((turn) => [turn, height - Math.abs(turn) * 0.1]),
    );
  clay.paint('stripe');
  band(clay, strap(0.196, 0.3), strapProfile(0.03, 0.013));
  clay.paint('cloth');
  band(clay, strap(0.196, 0.07), strapProfile(0.036, 0.019));

  clay.paint('paint', GRAPHITE);
  band(clay, around(skin, 0.236, 22), strapProfile(0.02, 0.008), { isClosed: true });
  clay.paint('stripe');
  band(clay, around(skin, 0.266, 24), strapProfile(0.032, 0.026), { isClosed: true });
}

export function sculptBoot(clay, side) {
  sculptSole(clay, side);
  sculptGrip(clay, side);
  sculptUpper(clay, side);
}
