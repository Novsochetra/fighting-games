import { pairsOf } from '../../../map/src/map-layers.js';
import { itemBox, regionBox } from './boxes.js';

const isPicked = (selection, layer, index) =>
  selection.some((ref) => ref.layer === layer && ref.index === index);

export function drawRegions(context, { map, kit, selection, palette, band }) {
  for (const layer of map.layers.filter((found) => found.type === 'regions')) {
    layer.items.forEach((item, index) => {
      const box = regionBox(kit, item);
      context.globalAlpha = 0.14;
      context.fillStyle = palette.region;
      context.fillRect(box.x, box.y, box.width, box.height);

      context.globalAlpha = 1;
      context.fillStyle = isPicked(selection, layer.id, index) ? palette.selected : palette.region;
      context.fillRect(box.x, box.y, box.width, band);
    });
  }
}

function drawPath(context, { pairs, baseline, palette }) {
  context.beginPath();
  pairs.forEach(([x, height]) => context.lineTo(x, baseline - height));
  context.lineTo(pairs[pairs.length - 1][0], baseline);
  context.lineTo(pairs[0][0], baseline);
  context.fillStyle = palette.ground;
  context.fill();
}

function drawPathLine(context, { pairs, baseline, palette, unit }) {
  context.beginPath();
  pairs.forEach(([x, height]) => context.lineTo(x, baseline - height));
  context.lineWidth = 1.5 * unit;
  context.strokeStyle = palette.point;
  context.stroke();
}

export function drawGround(context, { map, kit, selection, palette, unit, art }) {
  const baseline = kit.world.baseline;
  for (const layer of map.layers.filter((found) => found.type === 'ground')) {
    layer.paths.forEach((path, index) => {
      const pairs = pairsOf(path.points);
      if (art) {
        drawPathLine(context, { pairs, baseline, palette, unit });
      } else {
        drawPath(context, { pairs, baseline, palette });
      }

      const picked = selection.some((ref) => ref.layer === layer.id && ref.path === index);
      const size = 4 * unit;
      context.fillStyle = picked ? palette.selected : palette.point;
      for (const [x, height] of pairs) {
        context.fillRect(x - size / 2, baseline - height - size / 2, size, size);
      }
    });
  }
}

export function drawObjects(context, { map, kit, selection, palette, unit, art }) {
  for (const layer of map.layers.filter((found) => found.type === 'objects')) {
    layer.items.forEach((item, index) => {
      const box = itemBox(map, kit, item);
      context.globalAlpha = art ? 0.12 : 0.5;
      context.fillStyle = palette.object;
      context.fillRect(box.x, box.y, box.width, box.height);

      context.globalAlpha = 1;
      context.lineWidth = 1.5 * unit;
      context.strokeStyle = isPicked(selection, layer.id, index)
        ? palette.selected
        : palette.object;
      context.strokeRect(box.x, box.y, box.width, box.height);
    });
  }
}
