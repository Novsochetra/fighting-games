// the gate tower's light once the boss has fallen: its doorway brightens and the lamp on its
// plinth is lit. The door stands where the road's end cuts it, so these are offsets in the towers'
// zone and rows of the screen (phnom-banan/scripts/pb_door_fx.py draws the pictures)
const frames = (name) => Array.from({ length: 4 }, (_, frame) => `${name}-${frame}`);

const DOOR_LIGHT = {
  kind: 'loops',
  plane: 'front',
  loops: [
    { frames: frames('door-glow'), period: 8, x: 328, y: 98, blend: 'lighter' },
    { frames: frames('door-halo'), period: 7, x: 353, y: 108, blend: 'lighter' },
    { frames: frames('door-flame'), period: 7, x: 353, foot: 133 },
  ],
};

const DOOR_PICTURES = DOOR_LIGHT.loops.flatMap((loop) => loop.frames);

export const withDoorLight = ({ fx = [], afterBoss = [], ...air }) => ({
  ...air,
  fx: [...fx, ...DOOR_PICTURES],
  afterBoss: [...afterBoss, DOOR_LIGHT],
});
