import { add, cross, dot, normalize, scale, subtract } from '../lib/vectors.js';

const middleOf = (points) => scale(points.reduce(add), 1 / points.length);

export function createMeshBuilder() {
  const numbers = [];

  // The normal always points away from `center`, so a caller never has to mind the corners' order.
  const face = (points, center, look) => {
    let normal = normalize(cross(subtract(points[1], points[0]), subtract(points[2], points[0])));
    if (dot(normal, subtract(middleOf(points), center)) < 0) {
      normal = scale(normal, -1);
    }

    for (let i = 1; i + 1 < points.length; i++) {
      for (const point of [points[0], points[i], points[i + 1]]) {
        numbers.push(...point, ...normal, look.skin, look.part);
      }
    }
  };

  const band = (near, far, look) => {
    const center = middleOf([...near, ...far]);

    near.forEach((_, i) => {
      const next = (i + 1) % near.length;
      face([near[i], near[next], far[next]], center, look);
      face([near[i], far[next], far[i]], center, look);
    });
  };

  const loft = (rings, skins, part) =>
    skins.forEach((skin, i) => band(rings[i], rings[i + 1], { skin, part }));

  const plate = ({ outline, thickness, lift, skin, part }) => {
    const top = outline.map((point, i) => add(point, scale(lift, thickness[i] / 2)));
    const base = outline.map((point, i) => add(point, scale(lift, -thickness[i] / 2)));
    const center = middleOf(outline);
    face(top, center, { skin, part });
    face(base, center, { skin, part });

    outline.forEach((_, i) => {
      const next = (i + 1) % outline.length;
      face([top[i], top[next], base[next], base[i]], center, { skin, part });
    });
  };

  return { face, loft, plate, finish: () => new Float32Array(numbers) };
}
