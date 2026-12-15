// a ground written as `offset rise` pairs, a corner each, read into the spec's [offset, rise] list
export const groundOf = (text) => {
  const numbers = text.trim().split(/\s+/).map(Number);

  return numbers.flatMap((value, i) => (i % 2 ? [] : [[value, numbers[i + 1]]]));
};
