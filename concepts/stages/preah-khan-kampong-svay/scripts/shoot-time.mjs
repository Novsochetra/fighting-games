// What `shoot.mjs time` runs in the page at one spot of a road: the median and the 95th of 100 frames' drawing, a
// tick's own time, how many pictures a frame lays down and how many times over they cover the screen.
export const timeScript = ({ mission, x, frames }) => `
  const s = window.__shoot;
  const inFrame = document.getElementById('game').contentWindow;
  const { renderFrame } = await inFrame.eval("import('/games/steel-and-dust-2/src/render/render-frame.js')");
  const view = inFrame.__steelAndDust.view();
  const context = s.canvas.getContext('2d');
  s.seekAlong(s.game, s.missionAt(${mission}), ${x});
  s.ticks(60, false);
  await s.draw();

  const { drawImage } = context;
  let pictures = 0;
  let covered = 0;
  const sizeOf = ([image, ...at]) => {
    if (at.length > 4) return at.slice(6);
    return at.length > 2 ? at.slice(2) : [image.width, image.height];
  };
  context.drawImage = (...args) => {
    const { a, d } = context.getTransform();
    const [width, height] = sizeOf(args);
    pictures++;
    covered += Math.min(768, Math.abs(width * a)) * Math.min(432, Math.abs(height * d));
    drawImage.apply(context, args);
  };
  renderFrame(s.game, view);
  delete context.drawImage;

  let ran = 0;
  const each = [];
  for (let i = 0; i < ${frames}; i++) {
    const start = performance.now();
    s.ticks(1, false);
    const between = performance.now();
    renderFrame(s.game, view);
    context.getImageData(0, 0, 1, 1);
    ran += between - start;
    each.push(performance.now() - between);
  }

  each.sort((first, second) => first - second);
  return { draw: each[each.length >> 1], worst: each[Math.floor(each.length * 0.95)], tick: ran / ${frames},
    pictures, covered: covered / (768 * 432) };
`;
