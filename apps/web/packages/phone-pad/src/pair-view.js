// what a game shows to bring phones in, in its own words and painted by its own styles through
// these class names. The code, link and QR code come from the live service, so each goes in as
// text or as an image, never as markup
function element(document, tag, className, text) {
  const node = document.createElement(tag);
  node.className = className;
  if (text !== undefined) {
    node.textContent = text;
  }

  return node;
}

function phoneList(document, phones, words) {
  const list = element(document, 'ul', 'phone-pair-phones');
  const rows = phones.map(({ slot, way, lag }) =>
    element(document, 'li', `phone-pair-phone is-${way}`, words.phone(slot, way, lag)),
  );
  list.append(...(rows.length ? rows : [element(document, 'li', 'phone-pair-none', words.none)]));

  return list;
}

function roomView(document, { room, phones }, words) {
  const qr = element(document, 'img', 'phone-pair-qr');
  qr.src = room.qr;
  qr.alt = words.qrAlt;

  const code = element(document, 'p', 'phone-pair-code', words.typeCode);
  code.append(' ', element(document, 'strong', 'phone-pair-letters', room.code));
  const link = element(document, 'p', 'phone-pair-link', room.link);

  const list = phoneList(document, phones, words);

  return [element(document, 'p', 'phone-pair-scan', words.scan), qr, code, link, list];
}

// a room's phones change twice a second as their lag is timed: the QR code stays as it is, as an
// image put in again would flicker
function drawRoom(root, state, words) {
  const { ownerDocument: document } = root;
  const list = root.querySelector('.phone-pair-phones');
  if (list && root.dataset.room === state.room.code) {
    list.replaceWith(phoneList(document, state.phones, words));
    return;
  }

  root.dataset.room = state.room.code;
  root.replaceChildren(...roomView(document, state, words));
}

// `words` holds the game's own: opening, scan, qrAlt, typeCode, none, phone(slot, way, lag),
// closed(reason)
export function renderPairView(root, state, words) {
  const { ownerDocument: document } = root;

  if (state?.room && state.status === 'open') {
    drawRoom(root, state, words);
    return;
  }

  delete root.dataset.room;
  const said = state?.status === 'closed' ? words.closed(state.reason) : words.opening;
  root.replaceChildren(element(document, 'p', 'phone-pair-status', said));
}
