const SITE = 'https://www.khmerarcade.games/games/the-universe/';
const MEGABYTE = 1e6;

export const fileNameOf = (place, size) =>
  `the-universe-${place
    .toLowerCase()
    .replace(/[^\p{L}\p{N}]+/gu, '-')
    .replace(/^-|-$/g, '')}-${size}.jpg`;

const factsOf = ({ width, height, file }) =>
  `${width} × ${height}, ${(file.size / MEGABYTE).toFixed(1)} MB`;

function save({ file, address }, document) {
  const link = document.createElement('a');
  Object.assign(link, { href: address, download: file.name });
  link.click();
}

async function share({ file, place }, { navigator }) {
  try {
    await navigator.share({ files: [file], text: `${place}, in The Universe. ${SITE}` });

    return '';
  } catch (error) {
    return error.name === 'AbortError' ? '' : 'Sharing did not work. Save the photo instead';
  }
}

// Safari lets go of the click that allows a copy unless the picture is promised at once
async function copy({ file }, { navigator, ClipboardItem }, asPng) {
  try {
    await navigator.clipboard.write([new ClipboardItem({ 'image/png': asPng(file) })]);

    return 'Copied. Paste it in a chat or a post';
  } catch {
    return 'Copying did not work. Save the photo instead';
  }
}

export function createPhotoSheet({ find, window, asPng }) {
  const { document, navigator, URL } = window;
  const dialog = find('shot');
  let shown = null;

  const tell = (text) => {
    find('shotNote').textContent = text;
  };

  find('shotSave').addEventListener('click', () => save(shown, document));
  find('shotShare').addEventListener('click', async () => tell(await share(shown, window)));
  find('shotCopy').addEventListener('click', async () => {
    tell('Copying');
    tell(await copy(shown, window, asPng));
  });
  find('shotClose').addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => {
    find('shotPicture').removeAttribute('src');
    URL.revokeObjectURL(shown.address);
    shown = null;
  });

  return {
    get isOpen() {
      return dialog.open;
    },

    show(picture) {
      shown = { ...picture, address: URL.createObjectURL(picture.file) };
      find('shotPicture').src = shown.address;
      find('shotFacts').textContent = factsOf(shown);
      find('shotShare').hidden = !navigator.canShare?.({ files: [picture.file] });
      find('shotCopy').hidden = !(navigator.clipboard?.write && window.ClipboardItem);
      tell('');
      dialog.showModal();
    },
  };
}
