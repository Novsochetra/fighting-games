import { DEMO_PRESSES } from '../../data/move-demos/presses.js';
import { buttonWords } from './key-label.js';

export function keyRuns(steps, device) {
  const runs = [];

  for (const step of steps) {
    const label = buttonWords(DEMO_PRESSES[step].keys, device);
    const last = runs[runs.length - 1];

    if (last?.label === label) {
      last.count++;
    } else {
      runs.push({ label, count: 1 });
    }
  }

  return runs;
}

export const runsText = (runs) =>
  runs.map(({ label, count }) => (count > 1 ? `${label} x${count}` : label)).join(', ');

const runHtml = ({ label, count }) =>
  `<li class="demo-run">${label}<span class="demo-pips">${'<i class="demo-key"></i>'.repeat(count)}</span></li>`;

// one `.demo-key` for each press, in their order, which the stage lights as it plays them
export const runsHtml = (runs) => `<ol class="demo-keys">${runs.map(runHtml).join('')}</ol>`;
