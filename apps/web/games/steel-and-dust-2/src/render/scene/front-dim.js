import { createPainter } from '../painter.js';
import { layDim } from '../fighters/lay-dim.js';
import { isPitchDark, worldDims } from '../fighters/world-dims.js';
import { scratchOf } from './soft-cut.js';

function dimsOver({ game, backdrop, mission, cameraX }) {
  const zone = mission.zones.find(({ left, right }) => cameraX >= left && cameraX < right);

  return backdrop?.zoneScenes?.byName[zone?.scene]?.frontsDim ? worldDims(game) : [];
}

function painterOnScratch(painter, setLayer, scratch) {
  // soft-cut.js draws on the same canvas and says why it stays on the CPU
  const target = scratch.getContext('2d', { willReadFrequently: true });
  target.setTransform(1, 0, 0, 1, 0, 0);
  target.clearRect(0, 0, scratch.width, scratch.height);
  target.imageSmoothingEnabled = painter.context.imageSmoothingEnabled;

  const setScratchLayer = (...where) => {
    setLayer(...where);
    target.setTransform(painter.context.getTransform());
  };

  return [
    Object.assign(createPainter(target, null), { stamps: painter.stamps }),
    Object.assign(setScratchLayer, { shake: setLayer.shake }),
  ];
}

// an ultimate dims the world behind the one loosing it, and what hangs in front of the fight comes
// after that, or not at all in the pitch dark; where a zone asks (`frontsDim`), it is drawn apart and
// takes the same dim on its own pixels
export function drawUnderDims(painter, setLayer, scene, draw) {
  if (isPitchDark(scene.game)) {
    return;
  }

  const dims = dimsOver(scene);
  const scratch = dims.length ? scratchOf(painter.context) : null;
  if (!scratch) {
    draw(painter, setLayer);

    return;
  }

  const [front, setFront] = painterOnScratch(painter, setLayer, scratch);
  draw(front, setFront);

  setFront(0, true);
  front.context.globalCompositeOperation = 'source-atop';
  dims.forEach((dim) => layDim(front, dim, 0));
  front.context.globalCompositeOperation = 'source-over';

  const { context } = painter;
  context.save();
  context.setTransform(1, 0, 0, 1, 0, 0);
  context.globalAlpha = 1;
  context.drawImage(scratch, 0, 0);
  context.restore();
}
