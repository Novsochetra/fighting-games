import { VIEW_HEIGHT } from '../../../../src/config.js';

// a basin that runs dry has no level
const isSeen = ({ level, dry }) => !dry && Number.isFinite(level) && level < VIEW_HEIGHT;

// the first and the last flood of a road have no end of their own there
export const waterData = ({ water = [], floods = [] }, length) =>
  [...water, ...floods].filter(isSeen).map(({ from, to, level }) => {
    const x = Math.max(0, Math.round(from));

    return {
      x,
      y: Math.round(level),
      width: Math.min(length, Math.round(to)) - x,
      height: VIEW_HEIGHT - Math.round(level),
    };
  });
