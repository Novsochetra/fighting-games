// the pictures of the sheet before, let go of as the next one is shown
let addresses = [];

async function frameButton(doc, { frame, at, onGo }) {
  const address = URL.createObjectURL(await frame.picture);
  addresses.push(address);

  const item = Object.assign(doc.createElement('button'), { type: 'button' });
  const image = Object.assign(doc.createElement('img'), { src: address, alt: '', loading: 'lazy' });
  const words = [at + 1, ...frame.marks].join(' · ');
  item.append(image, Object.assign(doc.createElement('span'), { textContent: words }));

  item.addEventListener('click', () => onGo(at));

  return item;
}

export async function showAllFrames(parts, { frames, every, onGo }) {
  addresses.forEach((address) => URL.revokeObjectURL(address));
  addresses = [];

  const doc = parts.sheet.ownerDocument;
  const shown = frames
    .map((frame, at) => ({ frame, at, onGo }))
    .filter(({ frame, at }) => at % every === 0 || frame.marks.length > 0);
  parts.sheet.replaceChildren(...(await Promise.all(shown.map((one) => frameButton(doc, one)))));
}
