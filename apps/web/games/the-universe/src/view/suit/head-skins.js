export const MIDDLE = 1.675;
const SIZE = { wide: 0.26, tall: 0.257, front: 0.246, back: 0.27 };
const SQUARE = 2.35;

const ringAt = (height) => Math.max(0, 1 - Math.abs(height / SIZE.tall) ** SQUARE) ** (1 / SQUARE);

// round the head by turn and by roll, from the crown (0) to the chin (1)
export const shell = {
  at(turn, roll) {
    const angle = turn * Math.PI * 2;
    const height = Math.cos(roll * Math.PI);
    const ring = Math.sin(roll * Math.PI) ** (2 / SQUARE);
    const ahead = Math.cos(angle);

    return [
      Math.sin(angle) * ring * SIZE.wide,
      MIDDLE + Math.sign(height) * Math.abs(height) ** (2 / SQUARE) * SIZE.tall,
      ahead * ring * (ahead > 0 ? SIZE.front : SIZE.back),
    ];
  },

  core: () => [0, MIDDLE, 0],
};

const facing = (way) => ({
  at(x, y) {
    const depth = way > 0 ? SIZE.front : SIZE.back;

    return [
      x,
      MIDDLE + y,
      way * depth * Math.sqrt(Math.max(0, ringAt(y) ** 2 - (x / SIZE.wide) ** 2)),
    ];
  },

  core: () => [0, MIDDLE, 0],
});

export const front = facing(1);
export const back = facing(-1);
