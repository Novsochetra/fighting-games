const FIRST_SHOWN_AT = [1, 100, 210, 400, 600, 720, 770, 830, 900];

// A graphics card stops for seconds on the first sight of a new shader, so the story is drawn once,
// unseen, before it is told.
export function createRehearsal({ compile, draw }) {
  let left = [];
  let latest = 0;

  return {
    async prepare() {
      latest += 1;
      left = [];

      const mine = latest;
      await compile();

      if (mine === latest) {
        left = [...FIRST_SHOWN_AT];
      }
    },

    step() {
      if (left.length > 0) {
        draw(left.shift());
      }
    },
  };
}
