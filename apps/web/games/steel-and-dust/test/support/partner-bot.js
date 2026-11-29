// Player 2 of a recorded run for two: a fixed round of presses, the same every time, so the run
// replays exactly
export function steerPartner(input, tick) {
  input.held.right = tick % 500 < 350;
  input.held.left = tick % 500 >= 450;
  input.pressed.light = tick % 11 === 0;
  input.pressed.heavy = tick % 97 === 0;
  input.pressed.jump = tick % 40 === 0;
  input.pressed.ult = tick % 301 === 0;
}
