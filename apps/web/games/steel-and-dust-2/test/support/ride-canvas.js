// a painter that keeps what is drawn on it, in order, for the tests of what plays round a ride:
// each picture with its image, the box it is laid in and how strong, each flat box with its colour
export function rideCanvas() {
  const drawn = [];
  const context = {
    globalAlpha: 1,
    globalCompositeOperation: 'source-over',

    drawImage(image, ...box) {
      const [x, y, width, height] = box.length > 4 ? box.slice(4) : box;
      const from = box.length > 4 ? box.slice(0, 4) : null;
      drawn.push({ image, x, y, width, height, from, alpha: context.globalAlpha });
    },
  };
  for (const name of 'save restore beginPath rect clip translate scale setTransform'.split(' ')) {
    context[name] = () => {};
  }

  let color = null;
  const painter = {
    context,
    use: (value) => ((color = value), painter),
    alpha: (value) => ((context.globalAlpha = value), painter),

    rect: (x, y, width, height) => {
      drawn.push({ color, x, y, width, height, alpha: context.globalAlpha });

      return painter;
    },
  };

  return { painter, context, drawn };
}

export const pieceOf = (name, width, height) => ({ ready: true, image: { name, width, height } });
