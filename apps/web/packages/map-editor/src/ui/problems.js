import { mapProblems } from '../../../map/src/map-problems.js';
import { element } from './dom.js';

export function renderProblems(document, { map, kit }) {
  const problems = mapProblems(map, kit);
  const title = problems.length === 0 ? 'No problems' : `${problems.length} problems`;
  const list = element(
    document,
    'ul',
    { className: 'map-problems' },
    problems.map((problem) => element(document, 'li', { text: problem })),
  );

  return element(document, 'section', { className: problems.length ? 'has-problems' : '' }, [
    element(document, 'h2', { text: title }),
    list,
  ]);
}
