import { iceProps } from './props-ice.js';
import { landProps } from './props-land.js';

export const props = (land) => [...iceProps(land), ...landProps(land)];
