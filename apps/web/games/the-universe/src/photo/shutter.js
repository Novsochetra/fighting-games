import { captionFor } from './caption.js';
import { fileNameOf } from './photo-sheet.js';
import { planPicture } from './picture-plan.js';
import { takePicture } from './take-picture.js';

const FAILED = 'The photo did not work. Try a smaller size';

async function photoOf({ game, words, darkroom, isPhone }, { shape, size, hasCaption }) {
  const { place, era } = words();
  const longestSide = game.renderer.capabilities.maxTextureSize;
  const plan = planPicture({ screen: game.size, shape, size, longestSide, isPhone });
  const { width, height } = plan;

  const pixels = await takePicture(game, plan);
  const caption = hasCaption ? captionFor(plan, { place, era }) : null;
  const blob = await darkroom.develop({ pixels, width, height, caption });

  return {
    file: new File([blob], fileNameOf(place, size), { type: blob.type }),
    width,
    height,
    place,
  };
}

export function createShutter({ bar, ...kit }) {
  let isWorking = false;

  return async (settings) => {
    if (isWorking) {
      return null;
    }

    isWorking = true;
    bar.showWork(true);

    try {
      const photo = await photoOf(kit, settings);
      bar.showWork(false);

      return photo;
    } catch {
      bar.showWork(false, FAILED);

      return null;
    } finally {
      isWorking = false;
    }
  };
}
