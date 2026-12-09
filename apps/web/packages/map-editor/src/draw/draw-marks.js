// world px: about a fighter's width, so falls a step apart pile up into one hot spot
const MARK_RADIUS = 14;
const MARK_ALPHA = 0.3;

export function drawMarks(context, { marks, palette }) {
  context.globalAlpha = MARK_ALPHA;
  context.fillStyle = palette.heat;
  for (const mark of marks) {
    context.beginPath();
    context.arc(mark.x, mark.y, MARK_RADIUS, 0, Math.PI * 2);
    context.fill();
  }

  context.globalAlpha = 1;
}
