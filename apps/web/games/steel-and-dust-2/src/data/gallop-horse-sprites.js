// Balaha in every pose, near, far off and in the lake (np_gallop_horse.py, np_gallop_extra.py),
// held at his withers over the row his hooves stand on
export const GALLOP_HORSE_SPRITES = {
  npHorse: {
    file: 'np-horse.png',
    frameWidth: 148,
    frameHeight: 116,
    frames: 8,
    anchorX: 82,
    anchorY: 104,
    density: 2,
  },
  // standing, rearing, bowing, turning about and leaping, frame by frame (horse-poses.js names them)
  npHorsePoses: {
    file: 'np-horse-poses.png',
    frameWidth: 148,
    frameHeight: 140,
    frames: 18,
    anchorX: 82,
    anchorY: 136,
    density: 2,
  },
  npHorseFar: {
    file: 'np-horse-far.png',
    frameWidth: 54,
    frameHeight: 44,
    frames: 8,
    anchorX: 32,
    anchorY: 40,
    density: 2,
  },
  // Balaha in the lake: his gallop and his standing frames upside down, squashed and broken
  npHorseMirror: {
    file: 'np-horse-mirror.png',
    frameWidth: 148,
    frameHeight: 58,
    frames: 8,
    anchorX: 82,
    anchorY: 0,
    density: 2,
  },
  npHorsePosesMirror: {
    file: 'np-horse-poses-mirror.png',
    frameWidth: 148,
    frameHeight: 76,
    frames: 18,
    anchorX: 82,
    anchorY: 0,
    density: 2,
  },
};
