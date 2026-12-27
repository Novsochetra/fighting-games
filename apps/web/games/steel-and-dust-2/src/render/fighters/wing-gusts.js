import { FX_SPRITES, WORLD_SIZE, fxLength } from '../../data/fx-sprites.js';
import { bodyPoint } from '../../sim/fighters/body-point.js';
import { drawFxFrame, fxFrameAt } from '../fx/fx-sheets.js';
import { drawOnFoot } from '../fx/on-foot.js';

// a beat of the gale's strip is 16 ticks, its wings are down on the last half of it, and the sand they
// drive leaves him from the height of his chest
const BEAT = 16;
const WINGS_DOWN = 8;
const WINGS = { up: 34 };
// where the tip of the one wing he strikes with goes through
const TIP = { ahead: 26, up: 34 };
// the dust of the floor rises this far ahead of him: under the tip of that wing, and where the wind of both comes down in the
// gale, which is past the step he hovers at in the Garuda Court
const SHEET_AHEAD = { stroke: 18, gale: 72 };

function drawArc(painter, sheets, { name, fighter, from, age, facing }) {
  const { x, y } = bodyPoint(fighter, from);
  drawFxFrame(painter, sheets, {
    ...{ name, x, y, facing, scale: WORLD_SIZE },
    frame: fxFrameAt(name, age),
  });
}

// the dust a stroke drives along the floor before him, each way with a strip of its own: low tongues
function drawSheet(painter, sheets, { fighter, floor, floorAt, age, ahead }) {
  const { x, facing } = fighter;
  const name = facing > 0 ? 'krutDustGust' : 'krutDustGustLeft';
  if (age >= fxLength(name)) {
    return;
  }

  const at = x + facing * ahead;
  const { frameHeight } = FX_SPRITES[name];
  drawOnFoot(painter, sheets, {
    ...{ name, frame: fxFrameAt(name, age), floorAt },
    ...{ x: at, y: Math.max(floor, floorAt?.(at) ?? floor), foot: frameHeight },
  });
}

// the ticks since each beat of the gale whose sand is still in the air, the last one first
function beatsInAir({ moveTime, move }) {
  const down = moveTime - move.startup - WINGS_DOWN;
  const ages = [down % BEAT, (down % BEAT) + BEAT];

  return ages.filter((age) => age >= 0 && age <= down);
}

export function drawBeats(painter, sheets, { fighter, floor, floorAt }) {
  const { facing } = fighter;
  for (const age of beatsInAir(fighter)) {
    drawSheet(painter, sheets, { fighter, floor, floorAt, age, ahead: SHEET_AHEAD.gale });
    if (age < fxLength('krutDustBow')) {
      const at = { fighter, from: WINGS, age };
      drawArc(painter, sheets, { ...at, name: 'krutDustBow', facing });
      drawArc(painter, sheets, { ...at, name: 'krutDustBowThin', facing: -facing });
    }
  }
}

// `strokeAt`: the tick of its move the blow comes down on
export function drawStroke(painter, sheets, { fighter, floor, floorAt }) {
  const age = fighter.moveTime - fighter.move.strokeAt;
  if (age < 0) {
    return;
  }

  drawSheet(painter, sheets, { fighter, floor, floorAt, age, ahead: SHEET_AHEAD.stroke });
  if (age < fxLength('krutDustStroke')) {
    const { facing } = fighter;
    drawArc(painter, sheets, { name: 'krutDustStroke', fighter, from: TIP, age, facing });
  }
}
