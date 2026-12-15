const TICK = 1;
const SHORT = 0.45;
const FAINT = 0.5;

export function createTimelineMarks(doc) {
  const canvas = doc.createElement('canvas');
  canvas.className = 'timeline-marks';
  canvas.hidden = true;
  const track = doc.querySelector('[data-timeline-track]');
  track.insertBefore(canvas, track.querySelector('[data-timeline-playhead]'));

  return { canvas, drawn: '' };
}

function signature({ things, picked, edited, length }, canvas) {
  const keys = things.map((found) => `${found.key}@${found.box.left}`).join(',');

  return `${canvas.clientWidth}x${canvas.clientHeight}|${length}|${picked}|${[...edited]}|${keys}`;
}

function sizeTo(canvas) {
  const scale = canvas.ownerDocument.defaultView.devicePixelRatio || 1;
  canvas.width = Math.round(canvas.clientWidth * scale);
  canvas.height = Math.round(canvas.clientHeight * scale);
}

function tick(context, { x, color, tall }) {
  const { height } = context.canvas;
  const top = tall ? 0 : Math.round(height * (1 - SHORT));
  context.fillStyle = color;
  context.globalAlpha = tall ? 1 : FAINT;
  context.fillRect(
    Math.round(x),
    top,
    Math.max(TICK, Math.round(TICK * (tall ? 2 : 1))),
    height - top,
  );
}

export function drawTimelineMarks(marks, scene) {
  const { canvas } = marks;
  canvas.hidden = !scene.editing;
  const drawn = scene.editing ? signature(scene, canvas) : '';
  if (!scene.editing || drawn === marks.drawn) {
    marks.drawn = drawn;
    return;
  }

  marks.drawn = drawn;
  sizeTo(canvas);
  const context = canvas.getContext('2d');
  context.clearRect(0, 0, canvas.width, canvas.height);

  const at = (found) => ((found.box.left + found.box.width / 2) / scene.length) * canvas.width;
  const { colors } = scene;
  for (const found of scene.things) {
    const edited = scene.edited.has(found.key);
    tick(context, { x: at(found), color: edited ? colors.edited : colors.faint, tall: edited });
  }

  const picked = scene.things.find((found) => found.key === scene.picked);
  if (picked) {
    tick(context, { x: at(picked), color: colors.picked, tall: true });
  }
}
