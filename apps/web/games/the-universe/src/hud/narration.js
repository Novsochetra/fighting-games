const SECONDS_A_LETTER = 0.09;
const REST_SECONDS = 2;

export const readingSeconds = (text) => REST_SECONDS + text.length * SECONDS_A_LETTER;

export function createNarration(box, { setTimeout, clearTimeout }) {
  let timer = null;

  const hide = () => {
    clearTimeout(timer);
    box.classList.remove('told');
  };

  return {
    hide,

    show(title, text) {
      hide();

      const document = box.ownerDocument;
      const heading = document.createElement('strong');
      const line = document.createElement('span');
      heading.textContent = title;
      line.textContent = text;
      box.replaceChildren(heading, line);

      // the browser runs the entrance again only if it has laid the box out without the class
      void box.offsetWidth;
      box.classList.add('told');
      timer = setTimeout(hide, readingSeconds(text) * 1000);
    },
  };
}
