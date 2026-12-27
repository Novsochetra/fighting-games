// the Angkor Warrior's own effect strips, in assets/sprites/fx/, laid out as FX_SPRITES's; each name
// starts with `angkor`: the burst where a blow lands and the bigger one of his ultimate, the light
// that springs out of the road as he lands (anchored on the road), the needles his quick stabs throw
// and the ringed ones of the last stab (anchored where they leave the blade), and his dav as the
// weapon box shows it
export const ANGKOR_HEAVY_FX_SPRITES = {
  angkorBlow: { frameWidth: 40, frameHeight: 40, frames: 3, ticks: 3, anchorX: 20, anchorY: 20 },
  angkorBlast: { frameWidth: 60, frameHeight: 60, frames: 3, ticks: 3, anchorX: 30, anchorY: 30 },
  angkorBeam: { frameWidth: 96, frameHeight: 148, frames: 6, ticks: 4, anchorX: 48, anchorY: 147 },
  angkorNeedles: { frameWidth: 128, frameHeight: 80, frames: 7, ticks: 2, anchorX: 4, anchorY: 40 },
  angkorLance: { frameWidth: 128, frameHeight: 80, frames: 8, ticks: 2, anchorX: 4, anchorY: 40 },
  angkorDav: { frameWidth: 30, frameHeight: 30, frames: 1, ticks: 1, anchorX: 15, anchorY: 15 },
};
