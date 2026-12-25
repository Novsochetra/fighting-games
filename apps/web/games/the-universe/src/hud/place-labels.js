const LETTER = 8.4;
const SIDES = 16;
const HEIGHT = 22;

const boxOf = ({ x, y, text, isCentered }) => {
  const width = text.length * LETTER + SIDES;

  return { left: isCentered ? x - width / 2 : x, top: y, width, height: HEIGHT };
};

const touch = (one, other) =>
  one.left < other.left + other.width &&
  other.left < one.left + one.width &&
  one.top < other.top + other.height &&
  other.top < one.top + one.height;

export function withoutOverlap(labels, { most, taken = [], width: screen = Infinity }) {
  const boxes = [...taken];
  const placed = [];

  for (const label of [...labels].sort((one, other) => one.rank - other.rank)) {
    const box = boxOf(label);
    const isCut = box.left + box.width > screen;
    if (placed.length < most && !isCut && !boxes.some((other) => touch(box, other))) {
      boxes.push(box);
      placed.push(label);
    }
  }

  return placed;
}
