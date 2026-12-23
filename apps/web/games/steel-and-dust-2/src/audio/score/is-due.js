const HALF_TICK = 1 / 120;

// whether this is the tick nearest to `start`, for what can only be played at once
export const isDue = (context, start) => start - context.currentTime < HALF_TICK;
