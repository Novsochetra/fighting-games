import { randomOffset } from '../lib/random.js';
import { TAU } from '../lib/scalar.js';
import { add, normalize, scale } from '../lib/vectors.js';
import { MARK } from './ground-marks.js';
import { PUFF } from './puff-cloud.js';

const upward = (lift) => normalize([randomOffset(1), Math.random() * lift + 0.05, randomOffset(1)]);
const outward = () => normalize([randomOffset(1), randomOffset(1), randomOffset(1)]);
const STILL = [0, 0, 0];

const repeat = (count, make) => Array.from({ length: count }, (_, i) => make(i, i / count));

function flashOver(puffs, spot, size) {
  const wide = { from: 34 * size, upto: 66 * size, life: 0.13 };
  puffs.add({ kind: PUFF.flash, spot: [...spot], speed: [...STILL], ...wide });
}

export function shockRing(puffs, spot, { from, upto, life }) {
  puffs.add({ kind: PUFF.ring, spot: [...spot], speed: [...STILL], from, upto, life, grow: 0.6 });
}

function fire(puffs, spot, { size, aim, drift = STILL }) {
  repeat(30, () => {
    const away = aim();
    puffs.add({
      kind: PUFF.fire,
      spot: add(spot, scale(away, 8 * size)),
      speed: add(scale(away, (30 + Math.random() * 75) * size), drift),
      drag: 2.4,
      fall: -9,
      from: (9 + Math.random() * 9) * size,
      upto: (22 + Math.random() * 17) * size,
      life: 0.9 + Math.random() * 0.9,
      delay: Math.random() * 0.1,
    });
  });
}

function smokeColumn(puffs, spot, size) {
  repeat(34, (_, rise) =>
    puffs.add({
      kind: PUFF.soot,
      spot: add(spot, [randomOffset(20 * size), 6 + rise * 26, randomOffset(20 * size)]),
      speed: [randomOffset(9) + 5, 12 + rise * 34, randomOffset(9)],
      drag: 0.34,
      from: (8 + Math.random() * 8) * size,
      upto: (26 + Math.random() * 24 + rise * 12) * size,
      life: 5 + Math.random() * 5.5,
      delay: 0.12 + Math.random() * 0.75,
    }),
  );
}

export function sparks(puffs, spot, { count, size, aim, drift = STILL }) {
  repeat(count, () =>
    puffs.add({
      kind: PUFF.spark,
      spot: [...spot],
      speed: add(scale(aim(), (60 + Math.random() * 130) * size), drift),
      drag: 0.7,
      fall: 52,
      from: 1.8,
      upto: 0.7,
      life: 0.7 + Math.random() * 1.5,
    }),
  );
}

export function strikeLand({ puffs, ground }, spot) {
  const middle = add(spot, [0, 20, 0]);
  ground.flash(add(spot, [0, 30, 0]), 2.6);
  flashOver(puffs, middle, 2.8);
  fire(puffs, middle, { size: 2.8, aim: () => upward(1.1) });
  smokeColumn(puffs, spot, 2.4);
  sparks(puffs, add(spot, [0, 8, 0]), { count: 46, size: 1.7, aim: () => upward(1.3) });
  ground.addMark({ kind: MARK.scorch, spot: [...spot], radius: 96 });
}

function waterColumn(puffs, spot) {
  repeat(90, () => {
    const core = Math.random() ** 1.6;
    const wide = 7 + core * 24;
    puffs.add({
      kind: PUFF.spray,
      spot: add(spot, [randomOffset(12), 1, randomOffset(12)]),
      speed: [randomOffset(wide), 34 + (1 - core) * 104 + Math.random() * 20, randomOffset(wide)],
      drag: 0.25,
      fall: 38,
      from: 6 + Math.random() * 7,
      upto: 13 + Math.random() * 16,
      life: 2.6 + Math.random() * 2.2,
      delay: Math.random() * 0.22,
    });
  });
}

function waterRing(puffs, spot) {
  repeat(26, (_, turn) => {
    const [x, deep] = [Math.cos(turn * TAU), Math.sin(turn * TAU)];
    puffs.add({
      kind: PUFF.spray,
      spot: add(spot, [x * 16, 2, deep * 16]),
      speed: [x * 46, 13 + Math.random() * 8, deep * 46],
      drag: 1.1,
      fall: 9,
      from: 7,
      upto: 22 + Math.random() * 8,
      life: 1.9 + Math.random(),
    });
  });
}

export function strikeWater({ puffs, ground }, spot) {
  const low = add(spot, [0, 5, 0]);
  ground.flash(add(spot, [0, 20, 0]), 1.5);
  flashOver(puffs, low, 0.7);
  fire(puffs, low, { size: 0.7, aim: () => upward(1.1) });
  waterColumn(puffs, spot);
  waterRing(puffs, spot);
  ground.addMark({ kind: MARK.foam, spot: [...spot], radius: 58 });
}

export function burstInAir({ puffs, ground }, spot, { size = 0.8, drift = STILL } = {}) {
  ground.flash(spot, size);
  flashOver(puffs, spot, size);
  fire(puffs, spot, { size, aim: outward, drift });
  sparks(puffs, spot, { count: 26, size, aim: outward, drift });
  shockRing(puffs, spot, { from: 6 * size, upto: 88 * size, life: 0.5 });
}

export function breakApart(effects, spot, drift) {
  burstInAir(effects, spot, { size: 1.5, drift: scale(drift, 0.35) });

  repeat(7, () => {
    const speed = add(scale(drift, 0.5 + Math.random() * 0.4), scale(outward(), 55));
    repeat(16, (i) =>
      effects.puffs.add({
        kind: i % 4 ? PUFF.soot : PUFF.fire,
        spot: add(spot, scale(speed, i * 0.045)),
        speed: scale(speed, Math.max(0.1, 1 - i * 0.05)),
        drag: 0.9,
        fall: 26,
        from: 4 - i * 0.12,
        upto: 11,
        life: 1.7 + Math.random() * 1.4,
        delay: i * 0.055,
      }),
    );
  });
}
