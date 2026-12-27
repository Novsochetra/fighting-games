// the arrow over a cleared zone's way on, pointing down at it: a stem and a head drawn as one
// piece, outlined dark (E), gold (A), lit along its upper left (H) as every piece of the road is
const SHAPE = [
  '.....EEEEEEE.....',
  '.....EHAAAAE.....',
  '.....EHAAAAE.....',
  '.....EHAAAAE.....',
  '.....EHAAAAE.....',
  '.....EHAAAAE.....',
  'EEEEEEHAAAAEEEEEE',
  'EHHHHHHAAAAAAAAAE',
  '.EHHAAAAAAAAAAAE.',
  '..EHAAAAAAAAAAE..',
  '...EHAAAAAAAAE...',
  '....EHAAAAAAE....',
  '.....EHAAAAE.....',
  '......EHAAE......',
  '.......EAE.......',
  '........E........',
];
const WIDTH = SHAPE[0].length;
const INKS = { E: 'arrowEdge', A: 'arrow', H: 'core' };
const BOB = 3;
const BOB_PERIOD = 40;
export const ARROW = { width: WIDTH, height: SHAPE.length, bob: BOB };
// how far over the deck the arrow's tip hangs, unless its place says (`lift`)
export const LIFT = 64;

// each row's runs of one ink, so a row is a few rects, not a rect a pixel
function runsOf(line, row) {
  const runs = [];
  for (let column = 0; column < line.length; column++) {
    const ink = INKS[line[column]];
    const last = runs[runs.length - 1];
    if (ink && last?.ink === ink && last.to === column) {
      last.to = column + 1;
    } else if (ink) {
      runs.push({ ink, row, from: column, to: column + 1 });
    }
  }

  return runs;
}

const RUNS = SHAPE.flatMap(runsOf);

export function drawExitArrow(painter, spot) {
  const { x, width, floor, tick, colors, lift = LIFT, aside = 0 } = spot;
  const bob = Math.round(Math.sin((tick / BOB_PERIOD) * Math.PI * 2) * BOB);
  const left = Math.round(x + width / 2 - WIDTH / 2) - aside;
  const top = floor - lift - SHAPE.length + bob;

  RUNS.forEach(({ ink, row, from, to }) => {
    painter.use(colors[ink]).rect(left + from, top + row, to - from, 1);
  });
}
