import { SIEGE_BRUTE_FX_SPRITES } from '../../../../../src/data/siege-brute-fx-sprites.js';
import { TA_PROHM_SHEETS } from '../../../../../src/data/enemies/ta-prohm-sheets.js';

const SPRITES = '../../assets/sprites';
const BODY = TA_PROHM_SHEETS.siegeBrute;

const BODY_NAMES = {
  idle: 'Stands',
  walk: 'Walks',
  fist: 'Fist up, fist down',
  swing: 'Lifts, strikes, presses, pulls out',
  stride: 'Steps with his fist up',
  gun: 'Gun aims, gun fires',
  ram: 'Ready, runs',
  tank: 'Tank tips, roar',
  fall: 'Falls from the sky',
  hot: 'Kneels, belly open',
  hurt: 'Struck',
  ko: 'Beaten: kneels, lies',
};
const EFFECT_NAMES = {
  siegeMark: 'The floor breaks open: a blow comes here',
  siegeSmash: 'His fist breaks the floor',
  siegeTrail: 'Fire behind his fist',
  siegeDust: 'Dust under his feet',
  siegeBullet: 'Shot',
  siegeFlash: 'Flash at the gun',
  siegeHit: 'A shot hits',
  siegeBomb: 'Bomb',
  siegeBlast: 'Blast of a bomb',
  siegeWave: 'Wave on the floor',
  siegeVent: 'Fire out of his two pipes',
  siegeSmoke: 'Smoke',
};

const cellsOf = (count, cellAt) => Array.from({ length: count }, (_, i) => cellAt(i));

function bodyStrip([name, { row, frames }]) {
  const { frameWidth: width, frameHeight: height, feetX, feetY, file } = BODY;
  const cells = cellsOf(frames, (i) => ({
    ...{ left: i * width, top: row * height, width, height, anchor: { x: feetX, y: feetY } },
  }));

  return {
    ...{ id: `body-${name}`, name: BODY_NAMES[name] },
    strip: { address: `${SPRITES}/enemies/${file}`, cells },
  };
}

function effectStrip([name, sprite]) {
  const { frameWidth: width, frameHeight: height, frames, ticks, anchorX, anchorY } = sprite;
  const cells = cellsOf(frames, (i) => ({
    ...{ left: i * width, top: 0, width, height, ticks, anchor: { x: anchorX, y: anchorY } },
  }));

  return {
    ...{ id: `effect-${name}`, name: EFFECT_NAMES[name] },
    strip: { address: `${SPRITES}/fx/${name}.png`, cells },
  };
}

export const EFFECT_PICTURES = {
  name: 'Effect pictures',
  scenes: Object.entries(SIEGE_BRUTE_FX_SPRITES).map(effectStrip),
};

export const BODY_PICTURES = {
  name: 'Body pictures',
  scenes: Object.entries(BODY.strips).map(bodyStrip),
};
