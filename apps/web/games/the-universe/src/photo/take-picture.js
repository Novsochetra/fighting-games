import { WebGLRenderTarget } from '../vendor/three/three.module.min.js';
import { GRAIN } from '../view/grain.js';

const FINE_LAND = 1.4;

function setUp(game, { width, height, crop, smoothing }, film) {
  const { cam, opt, post, tall } = game;
  const seenHeight = tall / crop;

  opt.drawFar = Math.max(opt.drawFar, FINE_LAND);
  game.tall = height;
  game.lens *= crop;
  cam.aspect = width / height;
  GRAIN.value = height / seenHeight;
  post.resize(width, height, smoothing, { w: (seenHeight * width) / height, h: seenHeight });
  post.film = film;
}

function putBack(game, { drawFar, lens }) {
  game.opt.drawFar = drawFar;
  game.lens = lens;
  game.post.film = null;
  GRAIN.value = 1;
  game.resize();
}

// The world stands still, so drawing it once more on a bigger film shows the same moment.
export async function takePicture(game, plan) {
  const { width, height } = plan;
  const film = new WebGLRenderTarget(width, height, { depthBuffer: false });
  const before = { drawFar: game.opt.drawFar, lens: game.lens };

  try {
    setUp(game, plan, film);
    game.frame(0);
  } finally {
    putBack(game, before);
  }

  try {
    const pixels = new Uint8Array(width * height * 4);
    await game.renderer.readRenderTargetPixelsAsync(film, 0, 0, width, height, pixels);

    return pixels;
  } finally {
    film.dispose();
  }
}
