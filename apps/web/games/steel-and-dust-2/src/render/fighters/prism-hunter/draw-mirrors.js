import { flicker } from '../../fx/fine-pixels.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';

const FRAMES = { faces: 3, turned: 4, edge: 5, cracked: 6 };
const BEATS = 0.05;
const BOBS = 1.2;

const isSeen = ({ state }) => state !== 'under' && state !== 'gone';
const isBeside = ({ look, state }) => state !== 'falls' && look === 'hangs';

function frameOf({ look, turns, isCracked }, i) {
  if (turns > 0) {
    return FRAMES.edge;
  }

  if (isCracked) {
    return FRAMES.cracked;
  }

  return FRAMES[look] ?? i;
}

// he shook them loose under half his strength, and they never hang quite still again
function trembleOf({ shakes, time }, mirror, i) {
  const isShaking = mirror.trembles || (shakes && mirror.look === 'hangs');

  return isShaking ? { x: flicker(i, time >> 1) - 0.5, y: flicker(i + 9, time >> 1) - 0.5 } : null;
}

const TALL = 200;
const WIDE = 40;

function aboveFloor({ context }, { x, floor }, draw) {
  context.save();
  context.beginPath();
  context.rect(Math.round(x) - WIDE / 2, floor - TALL, WIDE, TALL);
  context.clip();
  draw();
  context.restore();
}

function drawMirror(painter, sheets, { boss, mirror, i }) {
  const { duel, facing } = boss;
  const bob = mirror.look === 'hangs' ? Math.sin(duel.time * BEATS + i * 2) * BOBS : 0;
  const tremble = trembleOf(duel, mirror, i) ?? { x: 0, y: 0 };
  drawFxFrame(painter, sheets, {
    ...{ name: 'hunterMirrors', frame: frameOf(mirror, i), facing: -facing },
    ...{ x: mirror.x + tremble.x * 2, y: mirror.y + bob + tremble.y * 2 },
  });
}

export function drawMirrors(painter, sheets, { boss, beside }) {
  boss.duel.mirrors.forEach((mirror, i) => {
    if (!isSeen(mirror) || isBeside(mirror) !== beside) {
      return;
    }

    const draw = () => drawMirror(painter, sheets, { boss, mirror, i });
    if (mirror.state === 'rises') {
      aboveFloor(painter, { x: mirror.x, floor: boss.y }, draw);
    } else {
      draw();
    }
  });
}
