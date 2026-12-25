export const firstSteps = (isTouch) =>
  isTouch
    ? {
        text: 'Walk with the stick',
        small: 'Drag to look round. Pinch out to see the whole planet',
      }
    : {
        text: 'Click the ground, or walk with WASD',
        small: 'Drag or press the arrow keys to look round. Press Space twice to fly',
      };

export const firstFlight = (isTouch) => ({
  text: isTouch
    ? 'Tap the white button to fly to what the orange frame shows'
    : 'Press Enter to fly to what the orange frame shows',
  small: isTouch
    ? 'Tap any star or planet to pick it. The stick flies the ship by hand'
    : 'Click any star or planet to pick it. W, A, S and D fly the ship by hand',
});
