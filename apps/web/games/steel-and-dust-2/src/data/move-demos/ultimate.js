import { ultimateOf } from '../ultimates/index.js';

const ALL_ROUND = [-46, 58, 120];

export const ultimateDemo = (heroId) => ({
  id: 'ult',
  name: ultimateOf(heroId).name,
  steps: ['ult'],
  raiders: ALL_ROUND,
});
