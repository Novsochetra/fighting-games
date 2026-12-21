// the tracker's own limits: a title of 300 characters and a picture of 15 MB
const MOST_TITLE = 300;
const MOST_DESCRIPTION = 8000;
const MOST_PICTURE_BYTES = 15 * 1024 * 1024;

export const MAX_NOTE_BYTES = 21 * 1024 * 1024;

const PNG_ADDRESS = /^data:image\/png;base64,([A-Za-z0-9+/]+={0,2})$/;
const PNG_START = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

const isText = (value, most) =>
  typeof value === 'string' && value.trim() !== '' && value.length <= most && !value.includes('\0');

function readPicture(address) {
  const [, base64] = (typeof address === 'string' && PNG_ADDRESS.exec(address)) || [];
  const bytes = base64 ? Buffer.from(base64, 'base64') : null;
  const isPng = bytes?.subarray(0, PNG_START.length).equals(PNG_START);

  return isPng && bytes.length <= MOST_PICTURE_BYTES ? bytes : null;
}

export function readNote(body) {
  const { title, description, picture } = body ?? {};
  const bytes = readPicture(picture);
  const isNote = bytes && isText(title, MOST_TITLE) && isText(description, MOST_DESCRIPTION);

  return isNote ? { ok: true, value: { title, description, picture: bytes } } : { ok: false };
}
