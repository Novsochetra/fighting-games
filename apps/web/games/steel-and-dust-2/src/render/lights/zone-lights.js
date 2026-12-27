import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_WIDTH } from '../../config.js';
import { shareSeen } from '../scene/ambient/light-sprites.js';
import { laidWith } from '../scene/layer-laying.js';
import { drawCone } from './cones.js';
import { drawWash } from './washes.js';

const inView = (from, to, cameraX) => to > cameraX && from < cameraX + VIEW_WIDTH;

// a zone's own light on the world (`lights`), behind the fighters: its washes first, the dark cut
// where the cones fall (`cut`), then the cones of daylight; a wash may glow brighter once the
// zone's exit waits for the heroes (`litAlpha`)
function drawZone(painter, { zone, colors, cameraX, tick, lit }) {
  const cones = zone.lights.filter((light) => light.kind === 'cone');
  for (const wash of zone.lights.filter((light) => light.kind === 'wash')) {
    if (inView(wash.from, wash.to, cameraX) && colors[wash.color]) {
      drawWash(painter, { wash, color: colors[wash.color], cones, cameraX, lit });
    }
  }

  for (const cone of cones) {
    const reach = Math.max(cone.topWidth, cone.floorWidth);
    if (inView(cone.x - reach, cone.x + reach, cameraX) && colors[cone.color ?? 'cone']) {
      drawCone(painter, {
        cone,
        color: colors[cone.color ?? 'cone'],
        moteColor: colors.mote,
        tick,
      });
    }
  }
}

// one with `frames` plays them, each such light on a beat of its own
function frameOf(art, { x }, tick) {
  if (!art?.frames?.length || !art.period) {
    return art;
  }

  return art.frames[Math.floor((tick + Math.round(x) * 7) / art.period) % art.frames.length];
}

// one that lies there for as long as what throws it is in sight (`seen`, camera offsets of its zone) comes and goes with it
function drawGlows(context, { zone, pieces, cameraX, tick }) {
  for (const glow of zone.lights.filter((light) => light.kind === 'glow')) {
    const art = frameOf(pieces?.[glow.piece], glow, tick);
    const half = art?.ready ? art.image.width / 2 : 0;
    const share = shareSeen(glow, cameraX - zone.left);
    if (half && share > 0 && inView(glow.x - half, glow.x + half, cameraX)) {
      const top = Math.round(glow.y - art.image.height / 2);
      const left = Math.round(glow.x - half);
      laidWith(context, { alpha: share }, () => context.drawImage(art.image, left, top));
    }
  }
}

// a lamp's glow (`glow`, a picture among the road's dressing `pieces`) goes over the washes and the
// cones, so its pool of light lies on the dark rather than under it
export function drawZoneLights(painter, { game, mission, cameraX, pieces = null }) {
  const colors = PAINTED_THEMES[mission.theme]?.lights;
  if (!colors) {
    return;
  }

  mission.zones.forEach((zone, index) => {
    if (zone.lights) {
      const lit = game.stage.zoneIndex === index && game.stage.exit?.phase === 'wait';
      drawZone(painter, { zone, colors, cameraX, tick: game.tickCount, lit });
      drawGlows(painter.context, { zone, pieces, cameraX, tick: game.tickCount });
    }
  });
}
