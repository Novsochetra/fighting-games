// the editor may ask for a map this build no longer has; the first one plays instead
export const startIndex = (maps, start) => (maps[start?.map] ? start.map : 0);
