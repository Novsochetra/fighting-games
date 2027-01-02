import { KING_COLORS } from '../../art/king-colors.js';
import { FLOOD } from '../../data/enemies/pressure-king-beats.js';
import { KING_AT } from '../../data/enemies/pressure-king-spots.js';
import { boltsOf, chargeOf, depthOf, isLive } from '../../sim/hazards/pressure-king-flood.js';
import { flicker, inLight } from './fine-pixels.js';
import { drawFloodBody } from './pressure-king-flood-body.js';
import { drawKingSplash } from './pressure-king-strips.js';
import { fillBar, fillBolt } from './whole-pixels.js';

const { bolt, charge, arc } = KING_COLORS;
const [, CLAW_UP] = KING_AT.clawUp;
const SKY = -60;
const AFTER = 9;
// the rows under its face that its charge runs in
const LIES = 3;
// what a bolt lights where it ends
const STRUCK = [
  { width: 24, height: 1 },
  { width: 14, height: 3 },
  { width: 6, height: 5 },
];
// sparks that run over the water, more and longer as the bolt comes near
function drawCharge(context, flood, { depth, share }) {
  const { left, right, floor, time } = flood;
  const arcs = Math.round(3 + share * 13);
  const beat = time >> 2;
  for (let i = 0; i < arcs; i++) {
    const x = left + flicker(i, beat) * (right - left);
    const long = 8 + share * 16 * flicker(i + 5, beat);
    const y = floor - depth + 1 + Math.floor(flicker(i + 9, beat) * LIES);
    const [from, to] = [
      { x: x - long / 2, y },
      { x: x + long / 2, y },
    ];
    context.fillStyle = i % 3 ? arc : bolt;
    fillBolt(context, {
      ...{ from, to, jags: 4, wide: 2 },
      flickers: (jag) => flicker(jag + i * 11, beat),
    });
  }
}

function drawBolts(context, flood) {
  const { claw, floor, time } = flood;
  const level = floor - depthOf(flood);
  const rod = { x: claw, y: floor - CLAW_UP };
  const ends = [rod, ...boltsOf(flood).map((x) => ({ x, y: level }))];
  ends.forEach((to, i) => {
    const way = {
      ...{ from: { x: to.x + (i - 1) * 16, y: SKY }, to, jags: 9, wide: 11 },
      flickers: (jag) => flicker(jag + i * 20, time >> 1),
    };
    context.fillStyle = arc;
    fillBolt(context, { ...way, thick: 5 });
    const middle = { x: to.x + 6, y: (SKY + to.y) / 2 };
    fillBolt(context, { ...way, to: { x: middle.x + 34, y: middle.y + 46 }, jags: 7, thick: 1 });
    context.fillStyle = bolt;
    fillBolt(context, { ...way, thick: 2 });
    STRUCK.forEach(({ width, height }) =>
      fillBar(context, { x: to.x - width / 2, y: to.y - height / 2, width, height }),
    );
  });
}

function crackleOnClaw(context, flood, share) {
  const at = { x: flood.claw, y: flood.floor - CLAW_UP };
  const beat = flood.time >> 2;
  for (let i = 0; i < 2 + share * 4; i++) {
    const angle = flicker(i, beat) * Math.PI * 2;
    const long = 8 + share * 12;
    const to = { x: at.x + Math.cos(angle) * long, y: at.y + Math.sin(angle) * long };
    const flickers = (jag) => flicker(jag + i * 7, beat);
    context.fillStyle = i % 2 ? charge : bolt;
    fillBolt(context, { from: at, to, jags: 3, wide: 3, flickers });
  }
}

export function drawFlood(painter, flood, sheets, { backdrop } = {}) {
  const { context } = painter;
  const depth = Math.round(depthOf(flood));
  if (depth <= 0) {
    return;
  }

  const isHit = isLive(flood);
  const since = flood.time - (flood.struckAt ?? -FLOOD.over);
  drawFloodBody(context, flood, { depth, backdrop, isHit: isHit && (since >> 1) % 2 === 0 });
  const share = chargeOf(flood);
  inLight(context, () => {
    if (share !== null || isHit) {
      drawCharge(context, flood, { depth, share: share ?? 1 });
    }

    if (share !== null) {
      crackleOnClaw(context, flood, share);
    }
  });
  if (since < AFTER) {
    drawBolts(context, flood);
  }

  for (const x of boltsOf(flood)) {
    drawKingSplash(painter, sheets, { x, y: flood.floor - depth, since });
  }
}
