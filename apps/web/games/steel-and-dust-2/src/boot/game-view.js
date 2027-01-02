import { createView } from '../render/create-view.js';
import { createDecodedImages } from './decoded-images.js';

export function createGameView({ window, canvas, baseUrl = '' }) {
  const decoded = createDecodedImages(window);
  const createCanvas = (width, height) => {
    const made = Object.assign(window.document.createElement('canvas'), { width, height });
    decoded.drawFromBitmaps(made.getContext('2d'));

    return made;
  };

  return createView({
    context: decoded.drawFromBitmaps(canvas.getContext('2d')),
    createCanvas,
    createImage: decoded.createImage,
    createRoadImage: decoded.createPlainImage,
    baseUrl,
  });
}
