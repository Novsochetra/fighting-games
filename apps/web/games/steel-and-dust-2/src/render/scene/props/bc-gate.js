import { RENDER_SCALE } from '../../../config.js';
import { BC_GATE } from '../../../data/bc-gate.js';
import { PROP_SPRITES } from '../../../data/prop-sprites.js';

export function loadGatePicture({ createImage, baseUrl }) {
  const gate = { image: createImage(), ready: false };
  gate.image.onload = () => {
    gate.ready = true;
  };
  gate.image.src = `${baseUrl}assets/sprites/props/${BC_GATE.file}`;

  return gate;
}

// 0 shut, the last one open. A hero on his way out finds it open however he came to be there
export function gateFrame({ gateRun, stage, tickCount }) {
  const open = BC_GATE.frames - 1;
  if (gateRun?.way === 'out') {
    return open;
  }

  if (stage?.sunBackAt === undefined) {
    return 0;
  }

  const age = tickCount - stage.sunBackAt - BC_GATE.opensAfter;

  return age < 0 ? 0 : Math.min(open, 1 + Math.floor(age / BC_GATE.frameTicks));
}

export const flameFrame = (tick) =>
  BC_GATE.frames + (Math.floor(tick / BC_GATE.flameTicks) % BC_GATE.flames);

export function drawGate(painter, { game, sheets, props }) {
  const wall = props.find((prop) => prop.kind === BC_GATE.door);
  if (!wall || !sheets.gate?.ready) {
    return;
  }

  const { width, feetX, feetY } = PROP_SPRITES[wall.kind];
  const { image } = sheets.gate;
  const left = Math.round(wall.x - feetX / RENDER_SCALE);
  const top = Math.round(wall.y - feetY / RENDER_SCALE);
  const drawn = [width / RENDER_SCALE, image.height / RENDER_SCALE];

  for (const frame of [gateFrame(game), flameFrame(game.tickCount)]) {
    const source = [frame * width, 0, width, image.height];
    painter.context.drawImage(image, ...source, left, top, ...drawn);
  }
}
