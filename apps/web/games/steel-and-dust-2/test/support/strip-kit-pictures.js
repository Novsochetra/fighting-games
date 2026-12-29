const TILE = 16;
const ATLAS = { width: 128, height: 176 };
// the atlas's own material is row 3; the walk line is the first row of the tops, row 1
const FILL_TOP = 3 * TILE;
const WALK_ROW = TILE;
const TOPS_WIDTH = 6 * TILE;
// the first and the last stone of a run are worn round where the run ends
const ROUND = 2;
const LEAST_FILL = { width: 384, height: 96 };
const TALLEST_FRINGE = 48;
// eight cells of its left side and eight of its right
const LEAST_MAT = 16 * TILE;
const MAT_HEIGHT = 6 * TILE;

const lightOf = ([red, green, blue]) => red * 0.3 + green * 0.59 + blue * 0.11;
const isMagenta = ([red, green, blue]) => red - green > 80 && blue - green > 40;
const range = (length) => Array.from({ length }, (_, i) => i);
const isWhole = (picture, x, y) => picture.alpha(x, y) === 255;
const onGrid = ({ width, height }) => width % TILE === 0 && height % TILE === 0;

const pixelsOf = ({ width, height }) =>
  range(width * height).map((i) => [i % width, Math.floor(i / width)]);

// how much the light jumps on average between two lines of a picture, where both are painted; `at`
// gives the place of the i-th pixel of a line
function jumpBetween(picture, { lines: [one, other], length, at }) {
  const jumps = range(length)
    .map((i) => [at(one, i), at(other, i)])
    .filter((pair) => pair.every(([x, y]) => isWhole(picture, x, y)))
    .map(([first, second]) =>
      Math.abs(lightOf(picture.rgb(...first)) - lightOf(picture.rgb(...second))),
    );

  return jumps.reduce((sum, jump) => sum + jump, 0) / Math.max(1, jumps.length);
}

// a picture that wraps jumps no more at its seam than at its loudest joint inside
function hasSeam(picture, { count, length, at }) {
  const jump = (lines) => jumpBetween(picture, { lines, length, at });
  const inside = range(count - 1).map((line) => jump([line, line + 1]));

  return jump([count - 1, 0]) > Math.max(...inside);
}

const seamAcross = (picture) =>
  hasSeam(picture, { count: picture.width, length: picture.height, at: (x, i) => [x, i] });
const seamDown = (picture) =>
  hasSeam(picture, { count: picture.height, length: picture.width, at: (y, i) => [i, y] });

const openOnRow = (picture, y, width, from = 0) =>
  range(width - from).some((x) => !isWhole(picture, from + x, y));

// a kit with long runs of its own (`mat`) is walked on its stone, so its walk line has no hole; one
// without may leave that to the blades that stand on it
function atlasProblems(atlas, { mat }) {
  if (atlas.width !== ATLAS.width || atlas.height !== ATLAS.height) {
    return ['kit: not 128 by 176'];
  }

  const isOpenFill = range(TILE).some((y) => openOnRow(atlas, FILL_TOP + y, ATLAS.width));

  return [
    Boolean(mat) &&
      openOnRow(atlas, WALK_ROW, TOPS_WIDTH - ROUND, ROUND) &&
      'kit: a hole in the walk line',
    isOpenFill && 'kit: a hole in its cells of fill',
  ];
}

function fillProblems(fill) {
  const isSmall = fill.width < LEAST_FILL.width || fill.height < LEAST_FILL.height;

  return [
    !onGrid(fill) && 'fill: off the grid',
    isSmall && 'fill: under 384 by 96',
    pixelsOf(fill).some(([x, y]) => !isWhole(fill, x, y)) && 'fill: a hole',
    seamAcross(fill) && 'fill: a seam where it wraps across',
    seamDown(fill) && 'fill: a seam where it wraps down',
  ];
}

// a low gap keeps the last rows of a fringe, so they hold its longest tips
function fringeProblems(fringe) {
  const { width, height } = fringe;

  return [
    width % TILE !== 0 && 'fringe: off the grid',
    height > TALLEST_FRINGE && 'fringe: over 48 tall',
    range(width).every((x) => fringe.alpha(x, height - 1) === 0) && 'fringe: a clear last row',
    seamAcross(fringe) && 'fringe: a seam where it wraps',
  ];
}

function matProblems(mat) {
  const isWrongSize = mat.width % TILE !== 0 || mat.width < LEAST_MAT || mat.height !== MAT_HEIGHT;

  return isWrongSize
    ? ['mat: not 96 tall on the grid, 256 wide or more']
    : [
        openOnRow(mat, WALK_ROW, mat.width) && 'mat: a hole in the walk line',
        seamAcross(mat) && 'mat: a seam where it wraps',
      ];
}

const PROBLEMS = {
  kit: atlasProblems,
  fill: fillProblems,
  fringe: fringeProblems,
  mat: matProblems,
};

// what the strip drawer would show wrong of a kit's pictures ({ kit, fill, fringe, mat }, the last
// two if it has them), in words
export function stripKitProblems(pictures) {
  return Object.entries(pictures).flatMap(([part, picture]) => {
    if (!picture) {
      return [`${part}: missing`];
    }

    const isPink = pixelsOf(picture).some(
      ([x, y]) => picture.alpha(x, y) > 0 && isMagenta(picture.rgb(x, y)),
    );

    return [...PROBLEMS[part](picture, pictures), isPink && `${part}: magenta left in it`].filter(
      Boolean,
    );
  });
}
