// a shake or a zoom punch lays the sheets of the ground on fractions of a pixel, and what stands far behind
// showed through the crack between two; on a road that asks (`sheetsLap`) a sheet's last column goes on half a
// pixel under the next one while the picture moves so
const isMoved = ({ shakeTime, kickX, kickY, zoom }) =>
  shakeTime > 0 || kickX !== 0 || kickY !== 0 || zoom.time > 0;

export const sheetsLap = (game, mission) =>
  Boolean(mission?.sheetsLap && game?.camera) && isMoved(game.camera);

export function lapUnder(context, { canvas, height, to }) {
  context.drawImage(canvas, canvas.width - 1, 0, 1, height, to - 0.5, 0, 1, height);
}
