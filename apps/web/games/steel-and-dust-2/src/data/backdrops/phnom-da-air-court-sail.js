const FRAMES = [0, 1, 2, 3].map((frame) => `court-sail-${frame}`);

// the corner of the sail that came loose from the raiders' heap, blown out past the tower's wall, on
// the tower's own pixels, two to one of the scene's
export const LOOSE_SAIL = {
  kind: 'loops',
  plane: 'road',
  loops: [{ frames: FRAMES, x: 378, y: 113, width: 9, height: 11, period: 8 }],
};

export const LOOSE_SAIL_FX = FRAMES;
