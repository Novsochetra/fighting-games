export const moved = (ring, x, deep) => ring.map(([left, y, far]) => [left + x, y, far + deep]);

const QUARTER = [
  [1, 0.44],
  [0.82, 0.44],
  [0.82, 0.82],
  [0.44, 0.82],
  [0.44, 1],
];

export const redented = (y, radius) => {
  const turns = [
    ([x, deep]) => [x, deep],
    ([x, deep]) => [-deep, x],
    ([x, deep]) => [-x, -deep],
    ([x, deep]) => [deep, -x],
  ];

  return turns.flatMap((turn) =>
    QUARTER.map((corner) => {
      const [x, deep] = turn(corner);

      return [x * radius, y, deep * radius];
    }),
  );
};

// The four sides of a building as frames: a spot is so far along the side, so far out of it, so high.
export const sidesOf = (halfX, halfZ) =>
  [
    { along: [0, 1], out: [1, 0], reach: halfX, half: halfZ },
    { along: [0, 1], out: [-1, 0], reach: halfX, half: halfZ },
    { along: [1, 0], out: [0, 1], reach: halfZ, half: halfX },
    { along: [1, 0], out: [0, -1], reach: halfZ, half: halfX },
  ].map((side) => ({
    ...side,

    spot: (place, away, y) => [
      side.along[0] * place + side.out[0] * (side.reach + away),
      y,
      side.along[1] * place + side.out[1] * (side.reach + away),
    ],
  }));

export const frameAt = ({ x = 0, deep = 0, east = false }) => ({
  spot: east
    ? (place, away, y) => [x + place, y, deep + away]
    : (place, away, y) => [x + away, y, deep + place],
});

// A line of [away, y, material] points, drawn out along a frame.
export function extrude(mesh, frame, { from, upto, line, core, part = 0 }) {
  const center = frame.spot((from + upto) / 2, core[0], core[1]);

  for (let i = 0; i + 1 < line.length; i++) {
    const [away, y, skin] = line[i];
    const [farther, higher] = line[i + 1];
    mesh.face(
      [
        frame.spot(from, away, y),
        frame.spot(upto, away, y),
        frame.spot(upto, farther, higher),
        frame.spot(from, farther, higher),
      ],
      center,
      { skin, part },
    );
  }
}
