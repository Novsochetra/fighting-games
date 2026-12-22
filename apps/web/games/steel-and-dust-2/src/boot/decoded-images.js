// Chrome lets go of a sprite's decoded pixels when it likes and decodes them again on its next
// draw, which held a busy fight's frame for 50 to 80 ms. A bitmap of each sprite stays decoded, so
// the canvases the game draws on are handed the bitmap in its place once it is made
export function createDecodedImages(window) {
  const bitmaps = new WeakMap();

  function keepDecoded(image) {
    window
      .createImageBitmap(image)
      .then((bitmap) => bitmaps.set(image, bitmap))
      .catch(() => bitmaps.delete(image));
  }

  return {
    createImage() {
      const image = new window.Image();
      if (window.createImageBitmap) {
        image.addEventListener('load', () => keepDecoded(image));
      }

      return image;
    },

    drawFromBitmaps(context) {
      const draw = context.drawImage.bind(context);
      context.drawImage = (source, ...rest) => draw(bitmaps.get(source) ?? source, ...rest);

      return context;
    },
  };
}
