// the raft's own picture holds its thatch: where the straw that hangs from it lies in that, in clumps
// of so many columns, how far each hangs lower as the rope pulls, and how far the whole eave gives as
// someone lands on it: clumps that give each by its own measure leave a row of square holes between them
const FRINGE = { left: 82, top: 14, width: 78, high: 5, clump: 6 };
const PULLED = 0.95;
const RUSTLED = { by: 1.6, eases: 12 };
const STRIDE = (Math.PI * 2) / 8;

export function hangOf({ horse, rustle, run }, clump) {
  const pulled = run.speed > 0 ? PULLED : 0;
  const sways = Math.round(pulled * Math.sin(horse.gait * STRIDE - clump * 0.8));
  const gives = Math.round(RUSTLED.by * Math.exp(-rustle / RUSTLED.eases));

  return gives || Math.max(0, sways);
}

export function drawThatchSway(context, { gallop, raft, image }) {
  if (!image) {
    return;
  }

  const { left, top, width, high, clump } = FRINGE;
  for (let i = 0; i < width / clump; i++) {
    const hangs = hangOf(gallop, i);
    if (hangs) {
      const from = left + i * clump;
      const x = Math.round(raft.x) - raft.deckLeft + from;
      const y = raft.y + (raft.bob ?? 0) - raft.topY + top + hangs;
      const cut = [from, top, clump, high].map((side) => side * raft.density);
      context.drawImage(image, ...cut, x, y, clump, high);
    }
  }
}
