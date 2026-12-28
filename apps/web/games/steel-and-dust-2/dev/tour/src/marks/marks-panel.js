export function findMarksPanel(doc) {
  const one = (name) => doc.querySelector(`[data-marks="${name}"]`);
  const names =
    'panel overlay show check status title list done doneTitle doneList unchecked uncheckedTitle uncheckedList'.split(
      ' ',
    );

  return { doc, ...Object.fromEntries(names.map((name) => [name, one(name)])) };
}

function make(doc, tag, more = {}) {
  return Object.assign(doc.createElement(tag), more);
}

const button = (doc, textContent, { className = '', onClick }) =>
  make(doc, 'button', { type: 'button', textContent, className, onclick: onClick });

const FOUND_BY_USER = 'Your note. ';

function wordsOf({ foundBy, sure, words }) {
  const from = foundBy === 'user' ? FOUND_BY_USER : '';

  return `${from}${words}${sure === 'low' ? ' Not sure.' : ''}`;
}

function answerButtons(doc, { id }, onState) {
  const row = make(doc, 'div', { className: 'marks-answers' });
  row.append(
    button(doc, 'Fixed', { onClick: () => onState(id, 'fixed') }),
    button(doc, 'It is fine', { onClick: () => onState(id, 'fine') }),
  );

  return row;
}

function numberButton(doc, { mark, number }, { picked, onPick }) {
  const isPicked = mark.id === picked;
  const pick = button(doc, String(number), {
    className: 'marks-number',
    onClick: () => onPick(mark.id),
  });
  pick.title = 'Go to this spot';
  pick.setAttribute('aria-current', String(isPicked));

  return pick;
}

// one row for all the marks that say the same, so a fault found all along a zone is read once
function openRow(doc, [words, same], shown) {
  const row = make(doc, 'li');
  const numbers = make(doc, 'div', { className: 'marks-numbers' });
  numbers.append(...same.map((one) => numberButton(doc, one, shown)));
  row.append(make(doc, 'p', { textContent: words }), numbers);

  const picked = same.find(({ mark }) => mark.id === shown.picked);
  if (picked) {
    row.append(answerButtons(doc, picked.mark, shown.onState));
  }

  return row;
}

const DONE_AS = { fixed: 'Fixed', fine: 'Fine' };

function doneRow(doc, { id, state, words }, onState) {
  const row = make(doc, 'li');
  row.append(
    `${DONE_AS[state]}: ${words} `,
    button(doc, 'Open again', { onClick: () => onState(id, 'open') }),
  );

  return row;
}

function titleOf({ name, numbered, total, isScanned }) {
  if (!isScanned) {
    return `${name}: not checked yet`;
  }

  const here = numbered.length;
  const more = total > here ? ` (${total} in the mission)` : '';

  return `${name}: ${here ? `${here} to look at` : 'nothing to look at'}${more}`;
}

export function renderMarks(panel, shown) {
  const { doc } = panel;
  const { numbered, done, notChecked, isScanned, hasMarks, onState } = shown;

  panel.panel.hidden = !hasMarks;
  panel.title.textContent = titleOf(shown);
  const rows = Map.groupBy(numbered, ({ mark }) => wordsOf(mark));
  panel.list.replaceChildren(...[...rows].map((row) => openRow(doc, row, shown)));
  panel.list.querySelector('[aria-current="true"]')?.scrollIntoView?.({ block: 'nearest' });

  panel.done.hidden = done.length === 0;
  panel.doneTitle.textContent = `Done (${done.length})`;
  panel.doneList.replaceChildren(...done.map((mark) => doneRow(doc, mark, onState)));

  const missing = isScanned ? notChecked : [];
  panel.unchecked.hidden = missing.length === 0;
  panel.uncheckedTitle.textContent = `Not looked at (${missing.length})`;
  panel.uncheckedList.replaceChildren(
    ...missing.map(({ name: fault, why }) => make(doc, 'li', { textContent: `${fault}: ${why}` })),
  );
}

export function showMarksStatus(panel, text, tone = '') {
  panel.status.textContent = text;
  panel.status.dataset.tone = tone;
}
