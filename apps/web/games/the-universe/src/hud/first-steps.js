export const firstSteps = (isTouch) =>
  isTouch
    ? {
        text: 'Walk with the stick',
        small: 'Drag to look round. Pinch out to see the whole planet',
      }
    : {
        text: 'Click the ground, or walk with WASD',
        small: 'Press Space twice to fly. Zoom out to see the whole planet',
      };

export const firstFlight = (isTouch) => ({
  text: isTouch ? 'Push the stick up to fly' : 'W to fly, drag or A and D to steer, Shift to boost',
  small: `${isTouch ? 'Tap' : 'Click'} any planet or star and the ship flies there by itself`,
});
