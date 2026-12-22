import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { RIDE_COLORS } from '../../art/ride-colors.js';

export const rideColors = (theme) => ({ ...RIDE_COLORS, ...PAINTED_THEMES[theme]?.ride });
