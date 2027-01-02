const ROWS = 3;
// marks this near in share of the slide's length would lie over each other on one row
const NEAR = 0.13;

const marksOf = (frames) =>
  frames.flatMap(({ marks }, at) => [...new Set(marks)].map((name) => ({ name, at })));

export function placeMarks(frames, length) {
  const ends = Array(ROWS).fill(-1);

  return marksOf(frames).map((mark) => {
    const share = mark.at / Math.max(1, length - 1);
    const free = ends.findIndex((end) => share - end >= NEAR);
    const row = free < 0 ? ends.indexOf(Math.min(...ends)) : free;
    ends[row] = share;

    return { ...mark, share, row };
  });
}

export function showMarks(parts, { frames, length, onGo }) {
  const doc = parts.marks.ownerDocument;
  const items = placeMarks(frames, length).map(({ name, at, share, row }) => {
    const item = doc.createElement('button');
    Object.assign(item, { type: 'button', textContent: name, title: `Frame ${at + 1}` });
    item.dataset.hit = String(name.endsWith('hit'));
    item.style.left = `${share * 100}%`;
    item.style.setProperty('--row', row);
    item.addEventListener('click', () => onGo(at));

    return item;
  });
  parts.marks.replaceChildren(...items);
}
