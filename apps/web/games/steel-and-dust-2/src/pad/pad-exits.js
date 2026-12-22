export function createPadExits(location) {
  const gamePage = () => {
    const url = new URL(location.href);
    url.search = '';

    return url;
  };

  return {
    reload: () => location.reload(),
    leavePad: () => location.replace(gamePage().href),

    joinPad(code) {
      const url = gamePage();
      url.searchParams.set('code', code);
      location.assign(url.href);
    },
  };
}
