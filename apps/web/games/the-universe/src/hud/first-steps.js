export const firstSteps = (isTouch) =>
  isTouch
    ? {
        text: 'Walk with the stick',
        small: 'Drag to look round. Pinch out to see the whole planet',
      }
    : {
        text: 'Click the ground, or walk with WASD',
        small: 'Drag, or hold Q or R, to turn the view. Press Space twice to fly',
      };

export const firstFlight = (isTouch) => ({
  text: isTouch
    ? 'Tap the white button to fly to what the orange frame shows'
    : 'Press Enter to fly to what the orange frame shows',
  small: isTouch
    ? 'The stick flies the ship by hand. Drag to see it from every side'
    : 'WASD flies the ship. Drag, or hold Q or R, to turn the view',
});
