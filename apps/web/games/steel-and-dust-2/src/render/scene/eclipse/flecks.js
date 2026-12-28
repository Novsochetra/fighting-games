import { GROUND_Y, VIEW_WIDTH } from '../../../config.js';
import { hashInt } from '../../../lib/math.js';
import { colorAt } from './by-phase.js';
import { toneRuns } from './pixel-runs.js';
import { biteOf } from './sun-phase.js';
import { bakedOnce, phaseStep } from './sun-pictures.js';
import { fleckTone } from './sun-shape.js';

const FRAME_TICKS = 9;
const SIZES = [3, 3, 4, 4, 5];
// each fleck has a square of its own, so a group is close and none lies on another
const ROOM = 12;

const share = (seed) => (hashInt(seed) % 1000) / 1000;

const thickness = (across, down) => 1.35 - Math.hypot(across * 2 - 1, down * 2 - 1);

export function fleckSpots({ width, height }, seed) {
  const [columns, rows] = [Math.floor(width / ROOM), Math.max(1, Math.floor(height / ROOM))];
  const squares = Array.from({ length: columns * rows }, (_, i) => [
    i % columns,
    Math.floor(i / columns),
  ]);

  return squares.flatMap(([column, row], i) => {
    const own = seed * 101 + i * 17;
    const thick = thickness((column + 0.5) / columns, (row + 0.5) / rows);
    if (share(own) > thick) {
      return [];
    }

    return [
      {
        x: Math.round((column + 0.25 + share(own + 1) * 0.5) * ROOM + (row % 2) * 5),
        y: Math.round((row + 0.25 + share(own + 2) * 0.5) * ROOM),
        radius: SIZES[hashInt(own + 4) % SIZES.length],
        beat: share(own + 5) * Math.PI * 2,
        cover: thick > 0.6 ? 1 : 0.7,
      },
    ];
  });
}

// the flecks are small under a whole sun, and drawn larger as it thins, so its crescent can be read in them
export function fleckNow({ x, y, radius, beat, cover }, { frame, phase }) {
  const open = 0.72 + 0.42 * Math.sin(frame * 0.13 + beat);
  const size = 0.65 + 0.45 * biteOf(phase);
  const drift = Math.sin(frame * 0.06) * 1.5 + Math.sin(frame * 0.11 + beat) * 0.6;

  return {
    x: x + Math.round(drift),
    y,
    radius: Math.round(radius * size * Math.min(1, open)),
    cover,
  };
}

function layGroup(context, spots, { frame, phase, color }) {
  context.fillStyle = color;
  for (const spot of spots) {
    const { x, y, radius, cover } = fleckNow(spot, { frame, phase });
    if (radius > 1) {
      context.globalAlpha = cover;
      toneRuns(radius, (dx, dy) => fleckTone(dx, dy, { radius, phase })).forEach((run) =>
        context.fillRect(x + run.x, y + run.y, run.width, 1),
      );
    }
  }
}

// the light lies on ground and walls alone: the group is cut to the stone of its stretch
function cutToStone(context, { left, top, stone }) {
  context.globalAlpha = 1;
  context.globalCompositeOperation = 'destination-in';
  context.drawImage(stone.canvas, stone.from - left, -top);
  context.globalCompositeOperation = 'source-over';
}

function groupPicture(eclipse, group, { frame, phase, colors, stone }) {
  const { left, top, width, height, seed } = group;
  const step = phaseStep(phase);
  const make = () => {
    const kept = eclipse.baked.get(`flecks-${seed}`)?.picture;
    const canvas = kept ?? eclipse.createCanvas(width, height);
    const context = canvas.getContext('2d');
    context.clearRect(0, 0, width, height);
    const color = colorAt(colors.flecks, phase);
    layGroup(context, fleckSpots(group, seed), { frame, phase: step, color });
    if (stone) {
      cutToStone(context, { left, top, stone });
    }

    return canvas;
  };

  return bakedOnce(eclipse, `flecks-${seed}`, { key: `${frame}-${step}`, make });
}

const inView = ({ left, width }, cameraX) => left + width > cameraX && left < cameraX + VIEW_WIDTH;

// a zone's groups of flecks, laid on the world: [{ at, rise, width, height, on }], `at` and `rise` their
// middle; those `on: 'wall'` lie on a carved wall behind the road, which is no stone of the road's own
export function placeFlecks(zone, groups = []) {
  return groups.map((group, i) => ({
    ...group,
    left: Math.round(zone.left + group.at - group.width / 2),
    top: Math.round(GROUND_Y - group.rise - group.height / 2),
    seed: zone.left + i,
  }));
}

export function drawFlecks(context, eclipse, { groups, cameraX, tick, light, colors, stoneAt }) {
  const frame = Math.floor(tick / FRAME_TICKS);
  context.save();
  context.globalCompositeOperation = 'screen';
  for (const group of groups.filter((each) => inView(each, cameraX))) {
    const stone = group.on === 'wall' ? null : stoneAt(group.left + group.width / 2);
    const picture = groupPicture(eclipse, group, { frame, phase: light.phase, colors, stone });
    context.globalAlpha = light.flecks * (group.alpha ?? 1);
    context.drawImage(picture, group.left, group.top);
  }

  context.restore();
}
