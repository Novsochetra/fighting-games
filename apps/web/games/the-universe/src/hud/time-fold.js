export function installTimeFold(button) {
  const { body } = button.ownerDocument;

  button.addEventListener('click', () => {
    const isUnfolded = body.classList.toggle('unfolded');

    button.setAttribute('aria-expanded', isUnfolded);
  });
}
