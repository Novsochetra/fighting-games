// rows are screen rows: a deck at rise 0 is 184, its lamp's flame some rows over it
const lamp = (x, head, floor, halo) => ({
  x,
  head,
  pool: { y: floor, width: 40 },
  ...(halo && { halo }),
});

export const VILLAGE_LAMPS = {
  kind: 'lampIntro',
  plane: 'front',
  lightFrom: -120,
  step: 70,
  ramp: 18,
  lamps: [
    lamp(-40, 165, 184),
    lamp(97, 141, 152),
    lamp(200, 165, 184),
    lamp(318, 161, 168),
    // the four on the market's screen in two sizes, never one stamped disc (round 9, row 7)
    lamp(506, 157, 168, 0.7),
    lamp(600, 107, 120),
    lamp(640, 171, 184, 0.7),
    lamp(702, 105, 120),
    lamp(800, 161, 168),
    lamp(1040, 161, 168),
    lamp(1120, 149, 168),
  ],
};
