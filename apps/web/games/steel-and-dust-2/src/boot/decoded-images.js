// Chrome lets go of a sprite's decoded pixels when it likes and decodes them again on its next
// draw, which held a busy fight's frame for 50 to 80 ms. A bitmap of each sprite stays decoded, so
// the canvases the game draws on are handed the bitmap in its place once it is made.
// Only Chromium gets them (`userAgentData` is its own): Safari keeps its pictures decoded by itself,
// and each bitmap there is one more copy in memory that it turns to the screen's format draw after
// draw, which took a road of thousands of pictures down to two frames a second
const losesPixels = ({ createImageBitmap, navigator }) =>
  Boolean(createImageBitmap && navigator?.userAgentData);

export function createDecodedImages(window) {
  const bitmaps = new WeakMap();

  function keepDecoded(image) {
    window
      .createImageBitmap(image)
      .then((bitmap) => bitmaps.set(image, bitmap))
      .catch(() => bitmaps.delete(image));
  }

  const createPlainImage = () => new window.Image();

  function createImage() {
    const image = createPlainImage();
    if (losesPixels(window)) {
      image.addEventListener('load', () => keepDecoded(image));
    }

    return image;
  }

  return {
    createImage,
    createPlainImage,

    drawFromBitmaps(context) {
      if (!losesPixels(window)) {
        return context;
      }

      const draw = context.drawImage.bind(context);
      context.drawImage = (source, ...rest) => draw(bitmaps.get(source) ?? source, ...rest);

      return context;
    },
  };
}
