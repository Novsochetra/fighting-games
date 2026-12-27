// pictures drawn on a stand-in canvas: each with its name, where it lay and how strong it was
export function pictureRecorder() {
  const drawn = [];
  const rects = [];
  const context = {
    globalAlpha: 1,
    save: () => {},
    restore: () => {},
    translate: () => {},
    scale: (x) => (context.isFlipped = x < 0),

    drawImage: (image, ...args) => {
      const [sourceX, sourceY, , rows, x, y, width, height] = args;
      const alpha = context.globalAlpha;
      const blend = context.globalCompositeOperation;
      const box = { sourceX, sourceY, rows, x, y, width, height };
      drawn.push({ name: image.name, ...box, alpha, blend, isFlipped: context.isFlipped });
      context.isFlipped = false;
    },
  };
  const painter = {
    context,

    use: (color) => {
      painter.color = color;

      return painter;
    },

    alpha: (value) => {
      context.globalAlpha = value;

      return painter;
    },

    rect: (x, y, width, height) => {
      rects.push({ x, y, width, height, alpha: context.globalAlpha, color: painter.color });

      return painter;
    },
  };

  return { painter, drawn, rects };
}

export const picturesOf = (sizes) =>
  Object.fromEntries(
    Object.entries(sizes).map(([name, [width, height]]) => [
      name,
      { ready: true, image: { name, width, height } },
    ]),
  );
