import { eclipseColors } from './eclipse-colors.js';
import { lightAt } from './light-table.js';
import { sunPhase } from './sun-phase.js';
import { phaseStep } from './sun-pictures.js';

// what the light does at this moment on this road, in steps too small to be seen
export function lightNow(scene) {
  const { eclipse } = scene.backdrop;
  const phase = sunPhase(scene);
  const light = lightAt(eclipse.light, phaseStep(phase), eclipseColors(scene.mission).tones);

  return { ...light, phase };
}
