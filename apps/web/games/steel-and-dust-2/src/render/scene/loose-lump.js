import { isOfTheWall } from './wall-brick.js';

export const isLoose = ({ state }) => state !== 'hanging' && state !== 'warning';

// a lump that is still part of the wall is that wall's own bricks, so all that shows of it is the
// crack round it (`names.seam`); once it has dropped, the notch it came out of (`names.scar`)
export const seamOf = (block, names) =>
  isOfTheWall(block) && !isLoose(block) ? (names.seam ?? null) : null;

export const scarOf = (block, names) =>
  isOfTheWall(block) && isLoose(block) ? (names.scar ?? null) : null;

export function drawOnWall(context, picture, { block, shake = 0 }) {
  if (picture) {
    context.drawImage(
      picture,
      Math.round(block.x - picture.width / 2) + shake,
      block.ceiling - picture.height,
    );
  }
}
