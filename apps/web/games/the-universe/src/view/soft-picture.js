const FIRST_HARD_EDGE = 925;

// Smoothing the edges of gas and stars, which have none, took two thirds of each frame's time.
export const isSoftPicture = ({ mode, time }) =>
  mode === 'map' || (mode === 'cosmic' && time < FIRST_HARD_EDGE);
