import { CAGE } from '../../../data/enemies/prism-hunter-beats.js';
import { FX_SPRITES } from '../../../data/fx-sprites.js';
import { drawFxFrame, fxFrameAt } from '../../fx/fx-sheets.js';
import { crackFrame } from '../../fx/prism-hunter-cracks.js';

const { warn, stands } = CAGE;
// how much of it is out of the floor on each tick as it breaks out: a little too far, and back
const RISES = [0.3, 0.72, 1.04, 1];
const SINKS = 1;
// its breaking is painted from the highest one: the others are in pieces at once
const HIGHEST = 0;
const WIDE = 120;
const TALL = 130;

function aboveFloor({ context }, { x, y }, draw) {
  context.save();
  context.beginPath();
  context.rect(Math.round(x) - WIDE / 2, y - TALL, WIDE, TALL);
  context.clip();
  draw();
  context.restore();
}

function drawStanding(painter, sheets, { age, kind, ...at }) {
  const out = RISES[Math.min(age, RISES.length - 1)];
  const tall = FX_SPRITES.hunterCrystal.frameHeight / 2;
  const crystal = { ...at, name: 'hunterCrystal', frame: kind, y: at.y + (1 - out) * tall };
  aboveFloor(painter, at, () => drawFxFrame(painter, sheets, crystal));
}

const runs = (name, age) => age < FX_SPRITES[name].frames * FX_SPRITES[name].ticks;

function drawOnce(painter, sheets, { name, age: since, skips = 0, ...at }) {
  const age = since + skips * FX_SPRITES[name].ticks;
  if (since >= 0 && runs(name, age)) {
    drawFxFrame(painter, sheets, { ...at, name, frame: fxFrameAt(name, age) });
  }
}

// the crystals are turned to both sides, but what goes off at their feet never is: two that face each other would look
// like one shape and its mirror image
function drawCrystal(painter, sheets, { age, tick, ...crystal }) {
  const { y, facing, kind, ahead } = crystal;
  const x = crystal.x + crystal.aside;
  if (age < 0) {
    const frame = crackFrame((Math.min(-1, age + ahead) + warn) / warn, tick + ahead);
    drawFxFrame(painter, sheets, { name: 'hunterCrack', frame, x, y });
    return;
  }

  if (age < stands) {
    drawStanding(painter, sheets, { age: Math.floor(age), kind, x, y, facing });
  }

  const broken = { name: 'hunterCrystalBreaks', age: age - stands, x, y };
  drawOnce(painter, sheets, { ...broken, skips: kind === HIGHEST ? 0 : 1 });
  drawOnce(painter, sheets, { name: 'hunterEruption', age, x, y });
}

// those of the shorter kinds stand before the high ones
export function drawCage(painter, sheets, { cage, time: tick }) {
  const crystals = [...(cage?.crystals ?? [])].sort((one, other) => other.tall - one.tall);
  for (const crystal of crystals) {
    drawCrystal(painter, sheets, { ...crystal, y: cage.floor + SINKS, tick });
  }
}
