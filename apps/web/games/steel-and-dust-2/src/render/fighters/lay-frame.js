// a frame lies in its sheet as one piece, or as `parts` put together at their places in it
export function layFrame(context, { image, sx, sy, width, height, x = 0, y = 0, parts }) {
  for (const part of parts ?? [{ sx, sy, width, height, x, y }]) {
    const { width: wide, height: tall } = part;
    context.drawImage(image, part.sx, part.sy, wide, tall, part.x, part.y, wide, tall);
  }
}
