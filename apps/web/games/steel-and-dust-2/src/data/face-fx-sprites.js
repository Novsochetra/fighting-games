const face = (frameHeight) => ({
  frameWidth: 268,
  frameHeight,
  frames: 1,
  ticks: 1,
  anchorX: 0,
  anchorY: 0,
});

// the painted faces laid down the side of the screen as an ultimate starts (`sidePanel`)
export const FACE_FX_SPRITES = {
  breakspinFace: face(478),
  redstormFace: face(437),
  thundermasterFace: face(404),
  bluetigerFace: face(404),
  nightviperFace: face(432),
  blossomroninFace: face(432),
  angkorFace: face(404),
};
