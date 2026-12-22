import { VIEW_WIDTH } from '../../../../src/config.js';

export function copyOf(canvas) {
  const copy = canvas.ownerDocument.createElement('canvas');
  Object.assign(copy, { width: canvas.width, height: canvas.height });
  copy.getContext('2d').drawImage(canvas, 0, 0);

  return copy;
}

function outline(context, { left, top, width, height }, { color, line }) {
  Object.assign(context, { strokeStyle: color, lineWidth: line });
  context.strokeRect(left - line / 2, top - line / 2, width + line, height + line);
}

// the outline runs round the box, never over what it marks: dark under bright, so it shows on any scene
export function markedPicture(picture, area, { bright, dark }) {
  const marked = copyOf(picture);
  const factor = marked.width / VIEW_WIDTH;
  const box = {
    left: area.left * factor,
    top: area.top * factor,
    width: area.width * factor,
    height: area.height * factor,
  };

  const context = marked.getContext('2d');
  outline(context, box, { color: dark, line: 3 * factor });
  outline(context, box, { color: bright, line: 1.5 * factor });

  return marked.toDataURL('image/png');
}
