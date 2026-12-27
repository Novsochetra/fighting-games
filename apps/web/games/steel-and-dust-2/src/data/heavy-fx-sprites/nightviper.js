// Night Viper's own effect strips, in assets/sprites/fx/, laid out as FX_SPRITES's; each name starts
// with `nightviper`: the burst where a blow lands and the bigger one of her ultimate, the storm of
// crossing cuts (it ends as it starts, so it plays round and round), the great cross it goes up in,
// and her two swords as the weapon box shows them
export const NIGHTVIPER_HEAVY_FX_SPRITES = {
  nightviperBlow: {
    frameWidth: 40,
    frameHeight: 40,
    frames: 3,
    ticks: 3,
    anchorX: 20,
    anchorY: 20,
  },
  nightviperBlast: {
    frameWidth: 60,
    frameHeight: 60,
    frames: 3,
    ticks: 3,
    anchorX: 30,
    anchorY: 30,
  },
  nightviperStorm: {
    frameWidth: 512,
    frameHeight: 416,
    frames: 8,
    ticks: 3,
    anchorX: 252,
    anchorY: 206,
  },
  nightviperBurst: {
    frameWidth: 512,
    frameHeight: 384,
    frames: 5,
    ticks: 4,
    anchorX: 256,
    anchorY: 192,
  },
  nightviperSwords: {
    frameWidth: 30,
    frameHeight: 30,
    frames: 1,
    ticks: 1,
    anchorX: 15,
    anchorY: 15,
  },
};
